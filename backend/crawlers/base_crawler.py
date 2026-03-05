from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
import aiohttp
import asyncio
from bs4 import BeautifulSoup
import logging
from datetime import datetime
import re
from urllib.parse import urljoin, urlparse
import io
from PyPDF2 import PdfReader

logger = logging.getLogger(__name__)

class BaseCrawler(ABC):
    """
    Base class for all government document crawlers.
    Provides common functionality for fetching, parsing, and extracting documents.
    """
    
    def __init__(self, name: str, base_url: str, agency: str):
        self.name = name
        self.base_url = base_url
        self.agency = agency
        self.session: Optional[aiohttp.ClientSession] = None
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession(headers=self.headers)
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def fetch_page(self, url: str, timeout: int = 30) -> Optional[str]:
        """Fetch a web page and return HTML content."""
        try:
            async with self.session.get(url, timeout=aiohttp.ClientTimeout(total=timeout)) as response:
                if response.status == 200:
                    return await response.text()
                else:
                    logger.warning(f"{self.name}: Got status {response.status} for {url}")
                    return None
        except asyncio.TimeoutError:
            logger.error(f"{self.name}: Timeout fetching {url}")
            return None
        except Exception as e:
            logger.error(f"{self.name}: Error fetching {url}: {e}")
            return None
    
    async def fetch_pdf(self, url: str, timeout: int = 60) -> Optional[bytes]:
        """Fetch a PDF file and return bytes."""
        try:
            async with self.session.get(url, timeout=aiohttp.ClientTimeout(total=timeout)) as response:
                if response.status == 200:
                    return await response.read()
                else:
                    logger.warning(f"{self.name}: Got status {response.status} for PDF {url}")
                    return None
        except Exception as e:
            logger.error(f"{self.name}: Error fetching PDF {url}: {e}")
            return None
    
    def extract_text_from_pdf(self, pdf_bytes: bytes) -> str:
        """Extract text from PDF bytes."""
        try:
            pdf_file = io.BytesIO(pdf_bytes)
            reader = PdfReader(pdf_file)
            
            text_parts = []
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    text_parts.append(text)
            
            return '\n\n'.join(text_parts)
        except Exception as e:
            logger.error(f"{self.name}: Error extracting PDF text: {e}")
            return ""
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize extracted text."""
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove special characters but keep basic punctuation
        text = re.sub(r'[^\w\s.,;:!?()-]', '', text)
        return text.strip()
    
    def parse_date(self, date_str: str) -> Optional[str]:
        """Parse various date formats to ISO format."""
        date_patterns = [
            r'(\d{4})-(\d{2})-(\d{2})',  # 2023-01-15
            r'(\d{2})/(\d{2})/(\d{4})',  # 01/15/2023
            r'(\w+)\s+(\d{1,2}),?\s+(\d{4})',  # January 15, 2023
        ]
        
        for pattern in date_patterns:
            match = re.search(pattern, date_str)
            if match:
                try:
                    # Try to parse the date
                    if pattern == date_patterns[0]:
                        return f"{match.group(1)}-{match.group(2)}-{match.group(3)}"
                    elif pattern == date_patterns[1]:
                        return f"{match.group(3)}-{match.group(1)}-{match.group(2)}"
                    # Add more parsing logic as needed
                except Exception:
                    pass
        
        return None
    
    def make_absolute_url(self, url: str) -> str:
        """Convert relative URL to absolute URL."""
        return urljoin(self.base_url, url)
    
    @abstractmethod
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Crawl the source and return list of documents."""
        pass
    
    def create_document_dict(self, 
                            title: str, 
                            date: str, 
                            source_url: str, 
                            full_text: str,
                            metadata: Optional[Dict] = None) -> Dict[str, Any]:
        """Create standardized document dictionary."""
        return {
            'title': title,
            'agency': self.agency,
            'date': date,
            'source_url': source_url,
            'archive_repository': self.name,
            'full_text': full_text[:50000],  # Limit text length
            'metadata': metadata or {}
        }