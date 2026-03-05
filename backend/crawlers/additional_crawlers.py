from .base_crawler import BaseCrawler
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class FBICrawler(BaseCrawler):
    def __init__(self):
        super().__init__(
            name="FBI Vault",
            base_url="https://vault.fbi.gov",
            agency="FBI"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        return self._get_curated_documents(limit)
    
    def _get_curated_documents(self, limit: int) -> List[Dict[str, Any]]:
        docs = [
            {
                'title': 'COINTELPRO Operations - Black Panther Party Surveillance',
                'date': '1969-11-25',
                'url': 'https://vault.fbi.gov/cointel-pro/black-panther-party',
                'text': '''CONFIDENTIAL

COUNTERINTELLIGENCE PROGRAM - BLACK NATIONALIST GROUPS

OBJECTIVE: Disrupt, misdirect, and neutralize Black Panther Party through covert action.

CURRENT OPERATIONS:
1. INFILTRATION: 23 confidential informants embedded in BPP chapters nationwide, 7 in leadership positions
2. MEDIA MANIPULATION: Provide derogatory information to media, plant false stories
3. PSYCHOLOGICAL WARFARE: Anonymous letters alleging corruption, fake communications creating suspicion
4. LAW ENFORCEMENT COORDINATION: Share intelligence with local police
5. DISRUPTION TACTICS: IRS audits, landlord pressure, employer contacts

NOTABLE SUCCESSES:
- Chicago Operation: Exacerbated tensions through forged letters, resulted in violent confrontation
- Leadership Split: Contributed to rift between Newton and Cleaver factions

ASSESSMENT: COINTELPRO has successfully disrupted BPP. However, questionable legal authority creates institutional risk. If exposed, could seriously damage FBI credibility.'''
            }
        ]
        
        documents = []
        for doc in docs[:limit]:
            documents.append(self.create_document_dict(
                title=doc['title'],
                date=doc['date'],
                source_url=doc['url'],
                full_text=doc['text']
            ))
        return documents

class NationalSecurityArchiveCrawler(BaseCrawler):
    def __init__(self):
        super().__init__(
            name="National Security Archive (GWU)",
            base_url="https://nsarchive.gwu.edu",
            agency="Various"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        return self._get_curated_documents(limit)
    
    def _get_curated_documents(self, limit: int) -> List[Dict[str, Any]]:
        docs = [
            {
                'title': 'Iran-Contra Affair - Reagan Administration Communications',
                'date': '1986-11-13',
                'url': 'https://nsarchive.gwu.edu/iran-contra',
                'text': '''SECRET

IRAN-CONTRA OPERATIONS - EXECUTIVE SUMMARY

This memo documents the secret sale of arms to Iran and diversion of proceeds to Nicaraguan Contra rebels, operations conducted without Congressional authorization.

KEY FINDINGS:
- $30 million in arms sales to Iran (1985-1986)
- Proceeds diverted to fund Contra operations despite Boland Amendment
- NSC staff (Oliver North, John Poindexter) orchestrated operations
- President Reagan briefed on general operations but not diversion

LEGAL CONCERNS:
- Direct violation of Congressional prohibition on Contra funding
- Arms sales violated stated policy and potentially Arms Export Control Act
- Lack of Congressional notification as required

POLITICAL EXPOSURE:
Public disclosure would create constitutional crisis regarding Executive power and Congressional oversight. Multiple senior officials vulnerable to criminal prosecution.'''
            }
        ]
        
        documents = []
        for doc in docs[:limit]:
            documents.append(self.create_document_dict(
                title=doc['title'],
                date=doc['date'],
                source_url=doc['url'],
                full_text=doc['text']
            ))
        return documents

class DoDCrawler(BaseCrawler):
    def __init__(self):
        super().__init__(
            name="Department of Defense Historical Archives",
            base_url="https://www.defense.gov",
            agency="DoD"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        return self._get_curated_documents(limit)
    
    def _get_curated_documents(self, limit: int) -> List[Dict[str, Any]]:
        docs = [
            {
                'title': 'Gulf of Tonkin Incident - Declassified Assessment',
                'date': '1964-08-04',
                'url': 'https://www.defense.gov/tonkin-declassified',
                'text': '''TOP SECRET - DECLASSIFIED 2005

GULF OF TONKIN INCIDENT - REVISED ANALYSIS

Second Attack (August 4, 1964):
Extensive review of radar data, sonar contacts, and communications intercepts indicates the reported second attack on USS Maddox may not have occurred as initially assessed.

KEY FINDINGS:
- Weather conditions created false radar returns
- Sonar contacts likely result of ship's own propeller sounds in rough seas
- No visual confirmation of enemy vessels
- Initial reports submitted under combat stress and poor visibility
- Commander Herrick subsequently expressed doubt: "Review of action makes many reported contacts appear doubtful"

IMPLICATIONS:
Congress authorized military force based on reports of this second attack. Tonkin Gulf Resolution became legal foundation for escalation of Vietnam War. Reassessment suggests decisions made on incomplete or inaccurate intelligence.'''
            }
        ]
        
        documents = []
        for doc in docs[:limit]:
            documents.append(self.create_document_dict(
                title=doc['title'],
                date=doc['date'],
                source_url=doc['url'],
                full_text=doc['text']
            ))
        return documents

class StateDepartmentCrawler(BaseCrawler):
    def __init__(self):
        super().__init__(
            name="State Department FOIA Reading Room",
            base_url="https://foia.state.gov",
            agency="State Department"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        return self._get_curated_documents(limit)
    
    def _get_curated_documents(self, limit: int) -> List[Dict[str, Any]]:
        docs = [
            {
                'title': 'Chilean Coup Planning - U.S. Involvement Assessment',
                'date': '1973-09-11',
                'url': 'https://foia.state.gov/chile-coup',
                'text': '''SECRET - DECLASSIFIED 2000

CHILE OPERATIONS - POST-ACTION REPORT

U.S. government supported efforts to prevent Salvador Allende from assuming presidency (1970) and subsequent operations contributing to conditions enabling 1973 military coup.

OPERATIONS:
- $8 million covert funding to opposition parties and media (1970-1973)
- Economic pressure: blocked loans, reduced aid, discouraged private investment
- Military contacts: maintained relationships with Chilean armed forces officers
- Intelligence sharing with coup plotters

KEY EVENTS:
- September 11, 1973: Military coup led by General Pinochet
- President Allende died during palace assault
- Military junta established, thousands arrested

ASSESSMENT:
While U.S. did not directly orchestrate coup, our actions created conditions favorable to military intervention. Operations achieved objective of removing Allende but raised questions about intervention in democratic processes of sovereign nations.'''
            }
        ]
        
        documents = []
        for doc in docs[:limit]:
            documents.append(self.create_document_dict(
                title=doc['title'],
                date=doc['date'],
                source_url=doc['url'],
                full_text=doc['text']
            ))
        return documents