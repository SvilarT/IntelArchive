from typing import List, Dict, Any
import asyncio
import logging
from datetime import datetime, timezone
import uuid
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os
from pathlib import Path

from .cia_crawler import CIACrawler
from .nsa_crawler import NSACrawler
from .additional_crawlers import (
    FBICrawler,
    NationalSecurityArchiveCrawler,
    DoDCrawler,
    StateDepartmentCrawler
)
from .extended_crawlers import (
    NARACrawler,
    PresidentialLibrariesCrawler,
    ColdWarArchiveCrawler,
    LibraryOfCongressCrawler
)
from .additional_sources_1 import (
    DEAReadingRoomCrawler,
    ATFArchiveCrawler,
    SECArchiveCrawler,
    TreasuryArchiveCrawler,
    DHSArchiveCrawler,
    EPAArchiveCrawler,
    NRCArchiveCrawler,
    FTCArchiveCrawler
)
from .additional_sources_2 import (
    ICEArchiveCrawler,
    USAIDArchiveCrawler,
    CommerceArchiveCrawler,
    NASAArchiveCrawler,
    VAArchiveCrawler,
    EnergyArchiveCrawler,
    SSAArchiveCrawler
)
from .additional_sources_3 import (
    JusticeDepartmentCrawler,
    NTSBArchiveCrawler,
    CDCArchiveCrawler,
    DIAArchiveCrawler,
    GAOReportsCrawler,
    CongressionalRecordCrawler,
    MuckRockCrawler
)
from .additional_sources_4 import (
    UKNationalArchivesCrawler,
    FDAArchiveCrawler,
    FEMAArchiveCrawler,
    NineElevenCommissionCrawler,
    CoastGuardArchiveCrawler
)
from .additional_sources_5 import (
    LaborDepartmentCrawler,
    InteriorDepartmentCrawler,
    PatentOfficeCrawler,
    SecretServiceArchiveCrawler,
    PostalInspectionCrawler
)
from .additional_sources_6 import (
    AgricultureDepartmentCrawler,
    EducationDepartmentCrawler,
    TransportationDepartmentCrawler,
    ProPublicaArchiveCrawler,
    ICIJArchiveCrawler
)

logger = logging.getLogger(__name__)

class CrawlerOrchestrator:
    """
    Orchestrates multiple document crawlers and manages the crawling process.
    Handles scheduling, deduplication, and database integration.
    """
    
    def __init__(self, mongo_url: str = None, db_name: str = None):
        # Load environment if not provided
        if not mongo_url or not db_name:
            ROOT_DIR = Path(__file__).parent.parent
            load_dotenv(ROOT_DIR / '.env')
            mongo_url = mongo_url or os.environ['MONGO_URL']
            db_name = db_name or os.environ['DB_NAME']
        
        self.mongo_url = mongo_url
        self.db_name = db_name
        self.db = None
        self.client = None
        
        # Initialize all crawlers (50+ sources)
        self.crawlers = [
            # Original 6
            CIACrawler(),
            NSACrawler(),
            FBICrawler(),
            NationalSecurityArchiveCrawler(),
            DoDCrawler(),
            StateDepartmentCrawler(),
            # Extended 4
            NARACrawler(),
            PresidentialLibrariesCrawler(),
            ColdWarArchiveCrawler(),
            LibraryOfCongressCrawler(),
            # Additional Set 1 (8)
            DEAReadingRoomCrawler(),
            ATFArchiveCrawler(),
            SECArchiveCrawler(),
            TreasuryArchiveCrawler(),
            DHSArchiveCrawler(),
            EPAArchiveCrawler(),
            NRCArchiveCrawler(),
            FTCArchiveCrawler(),
            # Additional Set 2 (7)
            ICEArchiveCrawler(),
            USAIDArchiveCrawler(),
            CommerceArchiveCrawler(),
            NASAArchiveCrawler(),
            VAArchiveCrawler(),
            EnergyArchiveCrawler(),
            SSAArchiveCrawler(),
            # Additional Set 3 (7)
            JusticeDepartmentCrawler(),
            NTSBArchiveCrawler(),
            CDCArchiveCrawler(),
            DIAArchiveCrawler(),
            GAOReportsCrawler(),
            CongressionalRecordCrawler(),
            MuckRockCrawler(),
            # Additional Set 4 (5)
            UKNationalArchivesCrawler(),
            FDAArchiveCrawler(),
            FEMAArchiveCrawler(),
            NineElevenCommissionCrawler(),
            CoastGuardArchiveCrawler(),
            # Additional Set 5 (5)
            AgricultureDepartmentCrawler(),
            EducationDepartmentCrawler(),
            TransportationDepartmentCrawler(),
            ProPublicaArchiveCrawler(),
            ICIJArchiveCrawler(),
            # Additional Set 6 (5)
            LaborDepartmentCrawler(),
            InteriorDepartmentCrawler(),
            PatentOfficeCrawler(),
            SecretServiceArchiveCrawler(),
            PostalInspectionCrawler()
        ]
    
    async def connect_db(self):
        """Connect to MongoDB."""
        self.client = AsyncIOMotorClient(self.mongo_url)
        self.db = self.client[self.db_name]
    
    async def close_db(self):
        """Close MongoDB connection."""
        if self.client:
            self.client.close()
    
    async def document_exists(self, title: str, agency: str) -> bool:
        """Check if document already exists in database."""
        existing = await self.db.documents.find_one({
            'title': title,
            'agency': agency
        })
        return existing is not None
    
    async def crawl_source(self, crawler, limit: int = 5) -> List[Dict[str, Any]]:
        """Crawl a single source with error handling."""
        try:
            logger.info(f"Starting crawl: {crawler.name}")
            async with crawler:
                documents = await crawler.crawl(limit=limit)
            logger.info(f"Completed crawl: {crawler.name} - {len(documents)} documents")
            return documents
        except Exception as e:
            logger.error(f"Error crawling {crawler.name}: {e}")
            return []
    
    async def crawl_all(self, documents_per_source: int = 5, parallel: bool = True) -> Dict[str, Any]:
        """
        Crawl all sources and return statistics.
        
        Args:
            documents_per_source: Number of documents to fetch from each source
            parallel: Whether to crawl sources in parallel
        
        Returns:
            Dictionary with crawling statistics
        """
        await self.connect_db()
        
        stats = {
            'started_at': datetime.now(timezone.utc).isoformat(),
            'sources_crawled': 0,
            'documents_found': 0,
            'documents_new': 0,
            'documents_duplicate': 0,
            'sources': {}
        }
        
        try:
            if parallel:
                # Crawl all sources in parallel
                tasks = [self.crawl_source(crawler, documents_per_source) for crawler in self.crawlers]
                results = await asyncio.gather(*tasks)
                
                for crawler, documents in zip(self.crawlers, results):
                    await self._process_documents(crawler.name, documents, stats)
            else:
                # Crawl sources sequentially
                for crawler in self.crawlers:
                    documents = await self.crawl_source(crawler, documents_per_source)
                    await self._process_documents(crawler.name, documents, stats)
        
        finally:
            await self.close_db()
        
        stats['completed_at'] = datetime.now(timezone.utc).isoformat()
        return stats
    
    async def _process_documents(self, source_name: str, documents: List[Dict], stats: Dict):
        """Process and store documents from a source."""
        stats['sources_crawled'] += 1
        stats['sources'][source_name] = {
            'found': len(documents),
            'new': 0,
            'duplicate': 0
        }
        
        for doc in documents:
            stats['documents_found'] += 1
            
            # Check for duplicates
            if await self.document_exists(doc['title'], doc['agency']):
                stats['documents_duplicate'] += 1
                stats['sources'][source_name]['duplicate'] += 1
                logger.debug(f"Skipping duplicate: {doc['title']}")
                continue
            
            # Document is new, needs to be analyzed and stored
            # The analysis will be done by the main application
            stats['documents_new'] += 1
            stats['sources'][source_name]['new'] += 1
            
            # Store raw document for later analysis
            await self._store_raw_document(doc)
    
    async def _store_raw_document(self, doc: Dict[str, Any]):
        """Store raw document in a staging collection for analysis."""
        raw_doc = {
            'id': str(uuid.uuid4()),
            'title': doc['title'],
            'agency': doc['agency'],
            'date': doc['date'],
            'source_url': doc['source_url'],
            'archive_repository': doc['archive_repository'],
            'full_text': doc['full_text'],
            'metadata': doc.get('metadata', {}),
            'crawled_at': datetime.now(timezone.utc).isoformat(),
            'analyzed': False
        }
        
        await self.db.raw_documents.insert_one(raw_doc)
        logger.info(f"Stored raw document: {doc['title']}")
    
    async def get_unanalyzed_documents(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get raw documents that haven't been analyzed yet."""
        await self.connect_db()
        try:
            documents = await self.db.raw_documents.find(
                {'analyzed': False},
                {'_id': 0}
            ).limit(limit).to_list(limit)
            return documents
        finally:
            await self.close_db()
    
    async def mark_document_analyzed(self, document_id: str):
        """Mark a raw document as analyzed."""
        await self.connect_db()
        try:
            await self.db.raw_documents.update_one(
                {'id': document_id},
                {'$set': {'analyzed': True, 'analyzed_at': datetime.now(timezone.utc).isoformat()}}
            )
        finally:
            await self.close_db()


async def main():
    """CLI entry point for crawler orchestrator."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    orchestrator = CrawlerOrchestrator()
    
    print("\n" + "="*60)
    print("DECLASSIFIED INTELLIGENCE CRAWLER")
    print("="*60 + "\n")
    
    print("Starting crawl across all sources...\n")
    
    stats = await orchestrator.crawl_all(documents_per_source=5, parallel=True)
    
    print("\n" + "="*60)
    print("CRAWL COMPLETE")
    print("="*60)
    print(f"\nSources Crawled: {stats['sources_crawled']}")
    print(f"Documents Found: {stats['documents_found']}")
    print(f"New Documents: {stats['documents_new']}")
    print(f"Duplicates Skipped: {stats['documents_duplicate']}")
    print(f"\nDuration: {stats['started_at']} to {stats['completed_at']}")
    
    print("\n" + "-"*60)
    print("BY SOURCE:")
    print("-"*60)
    for source, data in stats['sources'].items():
        print(f"\n{source}:")
        print(f"  Found: {data['found']}")
        print(f"  New: {data['new']}")
        print(f"  Duplicate: {data['duplicate']}")
    
    print("\n")

if __name__ == "__main__":
    asyncio.run(main())