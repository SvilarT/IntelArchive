import asyncio
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os
from document_crawler import DocumentCrawler
from emergentintegrations.llm.chat import LlmChat, UserMessage
import json
import uuid
from datetime import datetime, timezone

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

async def analyze_document_with_ai(title: str, full_text: str, agency: str, date: str) -> dict:
    try:
        api_key = os.environ.get('EMERGENT_LLM_KEY')
        chat = LlmChat(
            api_key=api_key,
            session_id=str(uuid.uuid4()),
            system_message="You are an expert intelligence analyst specializing in declassified government documents."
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
  "tags": ["5-8 relevant topic tags"],
  "interest_rating": 7.5,
  "entities": {{
    "people": ["list of key people mentioned"],
    "organizations": ["list of organizations"],
    "locations": ["list of locations"]
  }},
  "historical_context": "Brief explanation of why this matters",
  "controversy_level": "minor/moderate/high/explosive"
}}

Be specific and highlight what makes this document interesting."""
        
        user_message = UserMessage(text=analysis_prompt)
        response = await chat.send_message(user_message)
        
        response_text = response.strip()
        if response_text.startswith('```json'):
            response_text = response_text[7:]
        if response_text.endswith('```'):
            response_text = response_text[:-3]
        
        analysis = json.loads(response_text.strip())
        return analysis
        
    except Exception as e:
        print(f"AI analysis error: {e}")
        return {
            "summary": f"This {agency} document from {date} contains important historical information.",
            "key_takeaways": ["Document contains declassified information", "Historical significance", "Government operations insight", "Previously classified", "Public transparency"],
            "highlighted_quote": "[Document excerpt pending analysis]",
            "tags": ["Declassified", agency, "Historical"],
            "interest_rating": 5.0,
            "entities": {"people": [], "organizations": [agency], "locations": []},
            "historical_context": "Part of government declassification efforts.",
            "controversy_level": "moderate"
        }

async def seed_database():
    print("Starting database seeding...")
    
    # Clear existing documents
    await db.documents.delete_many({})
    print("Cleared existing documents")
    
    # Crawl documents
    crawler = DocumentCrawler()
    print("Crawling documents from sources...")
    raw_documents = await crawler.crawl_all_sources()
    print(f"Found {len(raw_documents)} documents")
    
    # Analyze and insert documents
    for i, raw_doc in enumerate(raw_documents):
        print(f"\nProcessing document {i+1}/{len(raw_documents)}: {raw_doc['title']}")
        
        analysis = await analyze_document_with_ai(
            raw_doc['title'],
            raw_doc['full_text'],
            raw_doc['agency'],
            raw_doc['date']
        )
        
        document = {
            "id": str(uuid.uuid4()),
            "title": raw_doc['title'],
            "agency": raw_doc['agency'],
            "date": raw_doc['date'],
            "document_date": raw_doc['date'],
            "summary": analysis['summary'],
            "key_takeaways": analysis['key_takeaways'],
            "highlighted_quote": analysis['highlighted_quote'],
            "tags": analysis['tags'],
            "interest_rating": analysis['interest_rating'],
            "source_url": raw_doc['source_url'],
            "archive_repository": raw_doc['archive_repository'],
            "full_text": raw_doc['full_text'],
            "entities": analysis.get('entities'),
            "historical_context": analysis.get('historical_context'),
            "controversy_level": analysis.get('controversy_level'),
            "reactions": {
                "explosive": 0,
                "insightful": 0,
                "disturbing": 0,
                "suspicious": 0,
                "historic": 0
            },
            "comments_count": 0,
            "views": 0,
            "created_at": datetime.now(timezone.utc).isoformat()
        }
        
        await db.documents.insert_one(document)
        print(f"✓ Inserted: {document['title']} (Interest: {document['interest_rating']})")
    
    print(f"\n✅ Database seeded with {len(raw_documents)} documents")
    client.close()

if __name__ == "__main__":
    asyncio.run(seed_database())