from fastapi import FastAPI, APIRouter, HTTPException, Query, BackgroundTasks
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional, Dict, Any
import uuid
from datetime import datetime, timezone
from emergentintegrations.llm.chat import LlmChat, UserMessage
import asyncio
import json
from crawlers.orchestrator import CrawlerOrchestrator
from models import User, UserSubscription, DocumentVersion
from notification_service import NotificationService

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

app = FastAPI()
api_router = APIRouter(prefix="/api")

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Pydantic Models
class Document(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    agency: str
    date: str
    document_date: Optional[str] = None
    summary: str
    key_takeaways: List[str]
    highlighted_quote: str
    tags: List[str]
    interest_rating: float
    source_url: str
    archive_repository: str
    full_text: Optional[str] = None
    entities: Optional[Dict[str, List[str]]] = None
    historical_context: Optional[str] = None
    controversy_level: Optional[str] = None
    reactions: Dict[str, int] = Field(default_factory=lambda: {"explosive": 0, "insightful": 0, "disturbing": 0, "suspicious": 0, "historic": 0})
    comments_count: int = 0
    views: int = 0
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class DocumentCreate(BaseModel):
    title: str
    agency: str
    date: str
    source_url: str
    archive_repository: str
    full_text: Optional[str] = None

class Comment(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    document_id: str
    user_name: str
    content: str
    upvotes: int = 0
    parent_id: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class CommentCreate(BaseModel):
    document_id: str
    user_name: str
    content: str
    parent_id: Optional[str] = None

class Reaction(BaseModel):
    document_id: str
    reaction_type: str
    user_id: str

class AnalysisRequest(BaseModel):
    title: str
    full_text: str
    agency: str
    date: str

# AI Analysis Service
class AIAnalyzer:
    def __init__(self):
        self.api_key = os.environ.get('EMERGENT_LLM_KEY')
        
    async def analyze_document(self, title: str, full_text: str, agency: str, date: str) -> Dict[str, Any]:
        try:
            chat = LlmChat(
                api_key=self.api_key,
                session_id=str(uuid.uuid4()),
                system_message="You are an expert intelligence analyst specializing in declassified government documents. Your role is to extract key insights, assess historical significance, and identify controversial or surprising information."
            ).with_model("anthropic", "claude-sonnet-4-5-20250929")
            
            analysis_prompt = f"""
Analyze this declassified document and provide a structured analysis:

Title: {title}
Agency: {agency}
Date: {date}

Document Text:
{full_text[:4000]}

Provide the following analysis in JSON format:
{{
  "summary": "150-300 word intelligence brief in engaging feed-style language",
  "key_takeaways": ["5 bullet points of most important revelations"],
  "highlighted_quote": "Most compelling or shocking direct quote from document",
  "tags": ["5-8 relevant topic tags like Cold War, UFO, Surveillance, etc"],
  "interest_rating": 7.5,
  "entities": {{
    "people": ["list of key people mentioned"],
    "organizations": ["list of organizations"],
    "locations": ["list of locations"]
  }},
  "historical_context": "Brief explanation of why this matters historically",
  "controversy_level": "minor/moderate/high/explosive"
}}

Be specific, engaging, and highlight what makes this document interesting."""
            
            user_message = UserMessage(text=analysis_prompt)
            response = await chat.send_message(user_message)
            
            # Parse JSON response
            response_text = response.strip()
            if response_text.startswith('```json'):
                response_text = response_text[7:]
            if response_text.endswith('```'):
                response_text = response_text[:-3]
            
            analysis = json.loads(response_text.strip())
            return analysis
            
        except Exception as e:
            logger.error(f"AI analysis error: {e}")
            # Fallback analysis
            return {
                "summary": f"This {agency} document from {date} contains important historical information that has been declassified. The document titled '{title}' provides insights into government operations during this period.",
                "key_takeaways": [
                    "Document contains declassified government information",
                    "Provides historical context for the time period",
                    "Offers insights into government operations",
                    "May reveal previously unknown details",
                    "Part of public transparency efforts"
                ],
                "highlighted_quote": "[Document excerpt pending analysis]",
                "tags": ["Declassified", agency, "Historical"],
                "interest_rating": 5.0,
                "entities": {"people": [], "organizations": [agency], "locations": []},
                "historical_context": "Part of government declassification efforts.",
                "controversy_level": "moderate"
            }

ai_analyzer = AIAnalyzer()
notification_service = NotificationService()

# API Routes
@api_router.get("/")
async def root():
    return {"message": "Declassified Intelligence Feed API"}

@api_router.get("/documents", response_model=List[Document])
async def get_documents(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    agency: Optional[str] = None,
    tag: Optional[str] = None,
    search: Optional[str] = None,
    sort_by: str = Query("created_at", regex="^(created_at|interest_rating|views)$")
):
    query = {}
    if agency:
        query["agency"] = agency
    if tag:
        query["tags"] = tag
    if search:
        query["$or"] = [
            {"title": {"$regex": search, "$options": "i"}},
            {"summary": {"$regex": search, "$options": "i"}}
        ]
    
    sort_order = -1
    documents = await db.documents.find(query, {"_id": 0}).sort(sort_by, sort_order).skip(skip).limit(limit).to_list(limit)
    
    for doc in documents:
        if isinstance(doc.get('created_at'), str):
            doc['created_at'] = datetime.fromisoformat(doc['created_at'])
    
    return documents

@api_router.get("/documents/{document_id}", response_model=Document)
async def get_document(document_id: str):
    doc = await db.documents.find_one({"id": document_id}, {"_id": 0})
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    
    if isinstance(doc.get('created_at'), str):
        doc['created_at'] = datetime.fromisoformat(doc['created_at'])
    
    # Increment views
    await db.documents.update_one({"id": document_id}, {"$inc": {"views": 1}})
    doc['views'] = doc.get('views', 0) + 1
    
    return doc

@api_router.post("/documents/analyze", response_model=Document)
async def analyze_document(request: AnalysisRequest):
    analysis = await ai_analyzer.analyze_document(
        request.title,
        request.full_text,
        request.agency,
        request.date
    )
    
    document = Document(
        title=request.title,
        agency=request.agency,
        date=request.date,
        document_date=request.date,
        summary=analysis["summary"],
        key_takeaways=analysis["key_takeaways"],
        highlighted_quote=analysis["highlighted_quote"],
        tags=analysis["tags"],
        interest_rating=analysis["interest_rating"],
        source_url="",
        archive_repository="",
        full_text=request.full_text,
        entities=analysis.get("entities"),
        historical_context=analysis.get("historical_context"),
        controversy_level=analysis.get("controversy_level")
    )
    
    doc_dict = document.model_dump()
    doc_dict['created_at'] = doc_dict['created_at'].isoformat()
    
    await db.documents.insert_one(doc_dict)
    return document

@api_router.post("/reactions")
async def add_reaction(reaction: Reaction):
    reaction_types = ["explosive", "insightful", "disturbing", "suspicious", "historic"]
    if reaction.reaction_type not in reaction_types:
        raise HTTPException(status_code=400, detail="Invalid reaction type")
    
    # Check if user already reacted
    existing = await db.user_reactions.find_one({
        "document_id": reaction.document_id,
        "user_id": reaction.user_id
    })
    
    if existing:
        # Update reaction
        old_type = existing["reaction_type"]
        if old_type != reaction.reaction_type:
            await db.documents.update_one(
                {"id": reaction.document_id},
                {"$inc": {f"reactions.{old_type}": -1, f"reactions.{reaction.reaction_type}": 1}}
            )
            await db.user_reactions.update_one(
                {"document_id": reaction.document_id, "user_id": reaction.user_id},
                {"$set": {"reaction_type": reaction.reaction_type}}
            )
    else:
        # New reaction
        await db.documents.update_one(
            {"id": reaction.document_id},
            {"$inc": {f"reactions.{reaction.reaction_type}": 1}}
        )
        await db.user_reactions.insert_one({
            "document_id": reaction.document_id,
            "user_id": reaction.user_id,
            "reaction_type": reaction.reaction_type
        })
    
    return {"success": True}

@api_router.get("/comments/{document_id}", response_model=List[Comment])
async def get_comments(document_id: str):
    comments = await db.comments.find({"document_id": document_id}, {"_id": 0}).sort("created_at", -1).to_list(1000)
    for comment in comments:
        if isinstance(comment.get('created_at'), str):
            comment['created_at'] = datetime.fromisoformat(comment['created_at'])
    return comments

@api_router.post("/comments", response_model=Comment)
async def create_comment(comment: CommentCreate):
    comment_obj = Comment(**comment.model_dump())
    doc_dict = comment_obj.model_dump()
    doc_dict['created_at'] = doc_dict['created_at'].isoformat()
    
    await db.comments.insert_one(doc_dict)
    await db.documents.update_one(
        {"id": comment.document_id},
        {"$inc": {"comments_count": 1}}
    )
    
    return comment_obj

@api_router.get("/trending", response_model=List[Document])
async def get_trending():
    # Calculate trending based on recent views and reactions
    documents = await db.documents.find({}, {"_id": 0}).sort("views", -1).limit(10).to_list(10)
    for doc in documents:
        if isinstance(doc.get('created_at'), str):
            doc['created_at'] = datetime.fromisoformat(doc['created_at'])
    return documents

@api_router.get("/tags")
async def get_tags():
    pipeline = [
        {"$unwind": "$tags"},
        {"$group": {"_id": "$tags", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 50}
    ]
    result = await db.documents.aggregate(pipeline).to_list(50)
    tags = [{"name": item["_id"], "count": item["count"]} for item in result]
    return tags

@api_router.get("/agencies")
async def get_agencies():
    agencies = await db.documents.distinct("agency")
    return agencies

# Crawler endpoints
@api_router.post("/crawl/trigger")
async def trigger_crawl(background_tasks: BackgroundTasks, documents_per_source: int = 5):
    """Trigger a manual crawl of all sources."""
    background_tasks.add_task(run_crawler_and_analyze, documents_per_source)
    return {
        "message": "Crawl initiated in background",
        "documents_per_source": documents_per_source
    }

@api_router.get("/crawl/status")
async def get_crawl_status():
    """Get status of unanalyzed documents."""
    count = await db.raw_documents.count_documents({"analyzed": False})
    return {
        "unanalyzed_documents": count
    }

@api_router.get("/crawl/stats")
async def get_crawl_stats():
    """Get crawler statistics."""
    total_docs = await db.documents.count_documents({})
    raw_docs = await db.raw_documents.count_documents({})
    unanalyzed = await db.raw_documents.count_documents({"analyzed": False})
    
    # Get documents by agency
    pipeline = [
        {"$group": {"_id": "$agency", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}}
    ]
    by_agency = await db.documents.aggregate(pipeline).to_list(100)
    
    return {
        "total_documents": total_docs,
        "raw_documents": raw_docs,
        "unanalyzed_documents": unanalyzed,
        "documents_by_agency": by_agency
    }

@api_router.get("/notifications")
async def get_notifications(limit: int = Query(10, ge=1, le=50)):
    """Get recent high-interest document notifications."""
    notifications = await db.notifications.find(
        {},
        {"_id": 0}
    ).sort("notified_at", -1).limit(limit).to_list(limit)
    return notifications

# User subscription management
@api_router.post("/users/subscribe")
async def create_subscription(email: str, name: str, subscription_type: str, value: str, notification_method: str = "email"):
    """Create or update user subscription."""
    # Find or create user
    user = await db.users.find_one({"email": email})
    if not user:
        user_obj = User(email=email, name=name)
        user_dict = user_obj.model_dump()
        user_dict['created_at'] = user_dict['created_at'].isoformat()
        await db.users.insert_one(user_dict)
        user_id = user_obj.id
    else:
        user_id = user['id']
    
    # Create subscription
    subscription = UserSubscription(
        user_id=user_id,
        subscription_type=subscription_type,
        value=value,
        notification_method=notification_method
    )
    
    sub_dict = subscription.model_dump()
    sub_dict['created_at'] = sub_dict['created_at'].isoformat()
    
    await db.subscriptions.insert_one(sub_dict)
    
    return {"success": True, "subscription_id": subscription.id}

@api_router.get("/users/{email}/subscriptions")
async def get_user_subscriptions(email: str):
    """Get all subscriptions for a user."""
    user = await db.users.find_one({"email": email}, {"_id": 0})
    if not user:
        return []
    
    subscriptions = await db.subscriptions.find(
        {"user_id": user['id'], "is_active": True},
        {"_id": 0}
    ).to_list(100)
    
    return subscriptions

@api_router.delete("/subscriptions/{subscription_id}")
async def delete_subscription(subscription_id: str):
    """Delete a subscription."""
    result = await db.subscriptions.update_one(
        {"id": subscription_id},
        {"$set": {"is_active": False}}
    )
    return {"success": result.modified_count > 0}

# Document versioning
@api_router.get("/documents/{document_id}/versions")
async def get_document_versions(document_id: str):
    """Get version history for a document."""
    versions = await db.document_versions.find(
        {"document_id": document_id},
        {"_id": 0}
    ).sort("version_number", -1).to_list(100)
    return versions

@api_router.post("/documents/{document_id}/track-change")
async def track_document_change(document_id: str, changes: List[str], changed_fields: List[str]):
    """Track a change to a document."""
    # Get current document
    current_doc = await db.documents.find_one({"id": document_id}, {"_id": 0})
    if not current_doc:
        raise HTTPException(status_code=404, detail="Document not found")
    
    # Get latest version number
    latest_version = await db.document_versions.find_one(
        {"document_id": document_id},
        {"_id": 0}
    ).sort("version_number", -1)
    
    version_number = (latest_version['version_number'] + 1) if latest_version else 1
    
    # Create version record
    version = DocumentVersion(
        document_id=document_id,
        version_number=version_number,
        changes=changes,
        changed_fields=changed_fields,
        previous_content={field: current_doc.get(field) for field in changed_fields}
    )
    
    version_dict = version.model_dump()
    version_dict['updated_at'] = version_dict['updated_at'].isoformat()
    
    await db.document_versions.insert_one(version_dict)
    
    return {"success": True, "version": version_number}

async def run_crawler_and_analyze(documents_per_source: int = 5):
    """Background task to crawl sources and analyze new documents."""
    try:
        logger.info("Starting background crawler...")
        
        # Run crawler
        orchestrator = CrawlerOrchestrator(mongo_url, db.name)
        stats = await orchestrator.crawl_all(documents_per_source=documents_per_source, parallel=True)
        
        logger.info(f"Crawler completed: {stats['documents_new']} new documents")
        
        # Analyze new documents
        if stats['documents_new'] > 0:
            await analyze_unanalyzed_documents()
        
    except Exception as e:
        logger.error(f"Background crawler error: {e}")

async def analyze_unanalyzed_documents():
    """Analyze raw documents that haven't been processed yet."""
    try:
        # Get unanalyzed documents
        raw_docs = await db.raw_documents.find({"analyzed": False}).to_list(10)
        
        for raw_doc in raw_docs:
            try:
                # Analyze with AI
                analysis = await ai_analyzer.analyze_document(
                    raw_doc['title'],
                    raw_doc['full_text'],
                    raw_doc['agency'],
                    raw_doc['date']
                )
                
                # Create analyzed document
                document = Document(
                    title=raw_doc['title'],
                    agency=raw_doc['agency'],
                    date=raw_doc['date'],
                    document_date=raw_doc['date'],
                    summary=analysis["summary"],
                    key_takeaways=analysis["key_takeaways"],
                    highlighted_quote=analysis["highlighted_quote"],
                    tags=analysis["tags"],
                    interest_rating=analysis["interest_rating"],
                    source_url=raw_doc['source_url'],
                    archive_repository=raw_doc['archive_repository'],
                    full_text=raw_doc['full_text'],
                    entities=analysis.get("entities"),
                    historical_context=analysis.get("historical_context"),
                    controversy_level=analysis.get("controversy_level")
                )
                
                # Store analyzed document
                doc_dict = document.model_dump()
                doc_dict['created_at'] = doc_dict['created_at'].isoformat()
                await db.documents.insert_one(doc_dict)
                
                # Mark raw document as analyzed
                await db.raw_documents.update_one(
                    {"id": raw_doc['id']},
                    {"$set": {"analyzed": True, "analyzed_at": datetime.now(timezone.utc).isoformat()}}
                )
                
                logger.info(f"Analyzed and stored: {raw_doc['title']}")
                
            except Exception as e:
                logger.error(f"Error analyzing document {raw_doc.get('title')}: {e}")
                continue
        
    except Exception as e:
        logger.error(f"Error in analyze_unanalyzed_documents: {e}")

app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()