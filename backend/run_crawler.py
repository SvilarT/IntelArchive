#!/usr/bin/env python3
"""
Automated Document Crawler and Analyzer

This script crawls declassified government documents from multiple sources,
analyzes them using AI, and stores them in the database.

Usage:
    python run_crawler.py [--docs-per-source N] [--analyze]
"""

import asyncio
import sys
import argparse
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from crawlers.orchestrator import CrawlerOrchestrator
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os
from emergentintegrations.llm.chat import LlmChat, UserMessage
import json
import uuid
from datetime import datetime, timezone
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Load environment
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
db_name = os.environ['DB_NAME']
api_key = os.environ.get('EMERGENT_LLM_KEY')


async def analyze_document(title: str, full_text: str, agency: str, date: str) -> dict:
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


async def analyze_and_store_documents(client):
    """Analyze raw documents and store in main collection."""
    db = client[db_name]
    
    # Get unanalyzed documents
    raw_docs = await db.raw_documents.find({"analyzed": False}).to_list(100)
    
    if not raw_docs:
        print("\n✓ No unanalyzed documents found")
        return 0
    
    print(f"\n📊 Analyzing {len(raw_docs)} documents...\n")
    
    analyzed_count = 0
    for i, raw_doc in enumerate(raw_docs, 1):
        try:
            print(f"[{i}/{len(raw_docs)}] Analyzing: {raw_doc['title']}")
            
            # Analyze with AI
            analysis = await analyze_document(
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
            await db.documents.insert_one(document)
            
            # Mark as analyzed
            await db.raw_documents.update_one(
                {'id': raw_doc['id']},
                {'$set': {
                    'analyzed': True,
                    'analyzed_at': datetime.now(timezone.utc).isoformat()
                }}
            )
            
            print(f"  ✓ Stored with interest rating: {analysis['interest_rating']}")
            analyzed_count += 1
            
        except Exception as e:
            logger.error(f"Error processing document: {e}")
            continue
    
    return analyzed_count


async def main():
    parser = argparse.ArgumentParser(description='Crawl and analyze declassified documents')
    parser.add_argument('--docs-per-source', type=int, default=5,
                       help='Number of documents to fetch from each source')
    parser.add_argument('--analyze', action='store_true',
                       help='Analyze and store documents after crawling')
    parser.add_argument('--analyze-only', action='store_true',
                       help='Only analyze existing raw documents, skip crawling')
    
    args = parser.parse_args()
    
    print("\n" + "="*70)
    print(" "*15 + "DECLASSIFIED INTELLIGENCE CRAWLER")
    print("="*70 + "\n")
    
    client = AsyncIOMotorClient(mongo_url)
    
    try:
        if not args.analyze_only:
            # Run crawler
            orchestrator = CrawlerOrchestrator(mongo_url, db_name)
            
            print(f"🔍 Crawling {len(orchestrator.crawlers)} sources...")
            print(f"📄 Fetching {args.docs_per_source} documents per source\n")
            
            stats = await orchestrator.crawl_all(
                documents_per_source=args.docs_per_source,
                parallel=True
            )
            
            # Print results
            print("\n" + "="*70)
            print("CRAWL COMPLETE")
            print("="*70)
            print(f"\n📊 Summary:")
            print(f"  • Sources Crawled: {stats['sources_crawled']}")
            print(f"  • Documents Found: {stats['documents_found']}")
            print(f"  • New Documents: {stats['documents_new']}")
            print(f"  • Duplicates: {stats['documents_duplicate']}")
            
            print("\n" + "-"*70)
            print("BY SOURCE:")
            print("-"*70)
            for source, data in stats['sources'].items():
                print(f"\n  {source}")
                print(f"    Found: {data['found']} | New: {data['new']} | Duplicate: {data['duplicate']}")
        
        # Analyze documents if requested
        if args.analyze or args.analyze_only:
            print("\n" + "="*70)
            print("ANALYZING DOCUMENTS")
            print("="*70)
            
            analyzed_count = await analyze_and_store_documents(client)
            
            print(f"\n✅ Analysis complete: {analyzed_count} documents processed")
        
        print("\n" + "="*70)
        print("DONE")
        print("="*70 + "\n")
        
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
