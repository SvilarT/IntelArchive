import asyncio
import logging
from datetime import datetime, timezone
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from crawlers.orchestrator import CrawlerOrchestrator
from motor.motor_asyncio import AsyncIOMotorClient
from emergentintegrations.llm.chat import LlmChat, UserMessage
import os
import json
import uuid
from pathlib import Path
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
db_name = os.environ['DB_NAME']
api_key = os.environ.get('EMERGENT_LLM_KEY')

class ScheduledCrawler:
    """
    Manages scheduled background crawling and analysis.
    Runs periodically to discover new documents.
    """
    
    def __init__(self):
        self.scheduler = AsyncIOScheduler()
        self.client = None
        self.db = None
        
    async def setup_db(self):
        """Initialize database connection."""
        self.client = AsyncIOMotorClient(mongo_url)
        self.db = self.client[db_name]
    
    async def close_db(self):
        """Close database connection."""
        if self.client:
            self.client.close()
    
    async def analyze_document(self, title: str, full_text: str, agency: str, date: str) -> dict:
        """Analyze document using AI."""
        try:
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
            logger.error(f"AI analysis error: {e}")
            return {
                "summary": f"This {agency} document from {date} contains important historical information.",
                "key_takeaways": ["Document contains declassified information"],
                "highlighted_quote": "[Document excerpt pending analysis]",
                "tags": ["Declassified", agency],
                "interest_rating": 5.0,
                "entities": {"people": [], "organizations": [agency], "locations": []},
                "historical_context": "Part of government declassification efforts.",
                "controversy_level": "moderate"
            }
    
    async def send_webhook_notification(self, document: dict):
        """Send webhook notification for high-interest documents."""
        if document['interest_rating'] >= 9.0:
            try:
                # Store notification in database
                notification = {
                    'id': str(uuid.uuid4()),
                    'document_id': document['id'],
                    'document_title': document['title'],
                    'interest_rating': document['interest_rating'],
                    'agency': document['agency'],
                    'notified_at': datetime.now(timezone.utc).isoformat(),
                    'type': 'high_interest_document'
                }
                
                await self.db.notifications.insert_one(notification)
                logger.info(f"🔥 HIGH INTEREST ALERT: {document['title']} (Rating: {document['interest_rating']})")
                
                # In production, you would send actual webhooks/emails here
                # Example: await send_email_notification(document)
                # Example: await send_push_notification(document)
                
            except Exception as e:
                logger.error(f"Webhook notification error: {e}")
    
    async def run_scheduled_crawl(self):
        """Execute scheduled crawl and analysis."""
        logger.info("⏰ Starting scheduled crawl...")
        
        try:
            await self.setup_db()
            
            # Run crawler
            orchestrator = CrawlerOrchestrator(mongo_url, db_name)
            stats = await orchestrator.crawl_all(documents_per_source=3, parallel=True)
            
            logger.info(f"Crawl completed: {stats['documents_new']} new documents found")
            
            # Analyze new documents
            if stats['documents_new'] > 0:
                raw_docs = await self.db.raw_documents.find({"analyzed": False}).to_list(100)
                
                for raw_doc in raw_docs:
                    try:
                        # Analyze with AI
                        analysis = await self.analyze_document(
                            raw_doc['title'],
                            raw_doc['full_text'],
                            raw_doc['agency'],
                            raw_doc['date']
                        )
                        
                        # Create document
                        document = {
                            'id': str(uuid.uuid4()),
                            'title': raw_doc['title'],
                            'agency': raw_doc['agency'],
                            'date': raw_doc['date'],
                            'document_date': raw_doc['date'],
                            'summary': analysis['summary'],
                            'key_takeaways': analysis['key_takeaways'],
                            'highlighted_quote': analysis['highlighted_quote'],
                            'tags': analysis['tags'],
                            'interest_rating': analysis['interest_rating'],
                            'source_url': raw_doc['source_url'],
                            'archive_repository': raw_doc['archive_repository'],
                            'full_text': raw_doc['full_text'],
                            'entities': analysis.get('entities'),
                            'historical_context': analysis.get('historical_context'),
                            'controversy_level': analysis.get('controversy_level'),
                            'reactions': {
                                'explosive': 0,
                                'insightful': 0,
                                'disturbing': 0,
                                'suspicious': 0,
                                'historic': 0
                            },
                            'comments_count': 0,
                            'views': 0,
                            'created_at': datetime.now(timezone.utc).isoformat()
                        }
                        
                        # Store document
                        await self.db.documents.insert_one(document)
                        
                        # Send notification if high interest
                        await self.send_webhook_notification(document)
                        
                        # Mark as analyzed
                        await self.db.raw_documents.update_one(
                            {'id': raw_doc['id']},
                            {'$set': {'analyzed': True, 'analyzed_at': datetime.now(timezone.utc).isoformat()}}
                        )
                        
                        logger.info(f"✅ Analyzed and stored: {document['title']} (Interest: {document['interest_rating']})")
                        
                    except Exception as e:
                        logger.error(f"Error processing document: {e}")
                        continue
            else:
                logger.info("No new documents to analyze")
        
        except Exception as e:
            logger.error(f"Scheduled crawl error: {e}")
        
        finally:
            await self.close_db()
    
    def start(self):
        """Start the scheduled crawler."""
        # Schedule crawl every 6 hours
        self.scheduler.add_job(
            self.run_scheduled_crawl,
            CronTrigger(hour='*/6'),  # Every 6 hours
            id='document_crawler',
            name='Document Discovery Crawler',
            replace_existing=True
        )
        
        # Also schedule a daily summary at 9 AM
        self.scheduler.add_job(
            self.generate_daily_summary,
            CronTrigger(hour=9, minute=0),  # Daily at 9 AM
            id='daily_summary',
            name='Daily Intelligence Summary',
            replace_existing=True
        )
        
        self.scheduler.start()
        logger.info("📅 Scheduled crawler started (runs every 6 hours)")
        logger.info("📊 Daily summary scheduled for 9:00 AM")
    
    async def generate_daily_summary(self):
        """Generate daily summary of new documents."""
        try:
            await self.setup_db()
            
            # Get documents from last 24 hours
            yesterday = datetime.now(timezone.utc).timestamp() - 86400
            
            # Count new documents
            count = await self.db.documents.count_documents({})
            
            logger.info(f"📊 Daily Summary: {count} total documents in database")
            
        except Exception as e:
            logger.error(f"Daily summary error: {e}")
        finally:
            await self.close_db()
    
    def stop(self):
        """Stop the scheduler."""
        self.scheduler.shutdown()
        logger.info("Scheduled crawler stopped")


async def main():
    """Run the scheduled crawler as a standalone service."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    logger.info("Starting Scheduled Crawler Service...")
    
    crawler = ScheduledCrawler()
    crawler.start()
    
    try:
        # Keep running
        while True:
            await asyncio.sleep(3600)  # Sleep for 1 hour
    except KeyboardInterrupt:
        logger.info("Shutting down...")
        crawler.stop()


if __name__ == "__main__":
    asyncio.run(main())