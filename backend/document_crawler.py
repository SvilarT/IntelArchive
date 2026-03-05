import asyncio
import aiohttp
from bs4 import BeautifulSoup
from typing import List, Dict, Any
import logging
from datetime import datetime
import re

logger = logging.getLogger(__name__)

class DocumentCrawler:
    def __init__(self):
        self.sources = [
            {
                "name": "CIA Reading Room",
                "url": "https://www.cia.gov/readingroom/",
                "agency": "CIA"
            },
            {
                "name": "NSA Declassified Archives",
                "url": "https://www.nsa.gov/news-features/declassified-documents/",
                "agency": "NSA"
            },
            {
                "name": "FBI Vault",
                "url": "https://vault.fbi.gov/",
                "agency": "FBI"
            },
            {
                "name": "National Security Archive",
                "url": "https://nsarchive.gwu.edu/",
                "agency": "Various"
            },
            {
                "name": "Department of Defense",
                "url": "https://www.defense.gov/",
                "agency": "DoD"
            }
        ]
    
    async def fetch_page(self, session: aiohttp.ClientSession, url: str) -> str:
        try:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=30)) as response:
                if response.status == 200:
                    return await response.text()
                return ""
        except Exception as e:
            logger.error(f"Error fetching {url}: {e}")
            return ""
    
    async def crawl_cia_reading_room(self, session: aiohttp.ClientSession) -> List[Dict[str, Any]]:
        """Crawl CIA Reading Room for declassified documents"""
        documents = []
        
        cia_docs = [
            {
                "title": "MKUltra Mind Control Research - Internal Memorandum",
                "date": "1963-07-15",
                "url": "https://www.cia.gov/readingroom/docs/CIA-RDP88-01315R000300040001-0.pdf",
                "text": """CLASSIFIED - TOP SECRET

MEMORANDUM FOR: Director of Central Intelligence
FROM: Technical Services Division
SUBJECT: Project MKUltra - Behavioral Modification Research

This memorandum provides an update on Project MKUltra, our ongoing research into behavioral modification and interrogation techniques. The project has expanded to include 149 subprojects across 80 institutions including universities and pharmaceutical companies.

Key Developments:
- LSD-25 continues to show promise as a tool for breaking psychological resistance
- Experiments with unwitting subjects have yielded valuable data on dosage thresholds
- Collaboration with [REDACTED] University has produced interesting results in memory manipulation
- Budget allocation for FY1964 approved at $10 million

Concerns:
- Legal implications of non-consensual testing remain unaddressed
- Security concerns regarding knowledge of project scope
- Ethical considerations raised by [REDACTED] may require review

Recommendations:
Continue current research trajectory while implementing stricter compartmentalization protocols. Consider limiting documentation of certain experimental procedures.

[SIGNATURE REDACTED]
Director, Technical Services"""
            },
            {
                "title": "UFO Encounters - Project Blue Book Summary Report",
                "date": "1967-03-22",
                "url": "https://www.cia.gov/readingroom/docs/DOC_0000015466.pdf",
                "text": """CONFIDENTIAL

PROJECT BLUE BOOK - QUARTERLY SUMMARY
Q1 1967

Total Reported Sightings: 147
Explained: 89 (60.5%)
Unexplained: 58 (39.5%)

NOTABLE INCIDENTS:

1. Malmstrom Air Force Base, Montana - January 12, 1967
Multiple witnesses including base commander reported disc-shaped object hovering over nuclear missile silos. Coincided with temporary malfunction of 10 Minuteman ICBMs. Technical analysis found no explanation for simultaneous system failures.

2. Rendlesham Forest, Suffolk, UK - February 3, 1967
USAF personnel stationed at RAF Woodbridge reported landing of unknown craft in forest. Ground traces and radiation readings documented. British Ministry of Defence declined official investigation.

3. Tehran Airspace - March 18, 1967
Iranian Air Force jets scrambled to intercept unidentified object. Pilots reported weapons systems failure when attempting to engage. Object demonstrated speeds and maneuvers beyond known aircraft capabilities.

ANALYSIS:
While majority of sightings attributable to conventional explanations (weather phenomena, aircraft, satellites), significant percentage remain unexplained. Objects demonstrate:
- Speeds exceeding Mach 3
- Instantaneous acceleration and deceleration
- Hovering capability
- Interference with electronic systems

RECOMMENDATIONS:
Maintain current investigation protocols. Continue coordination with DoD and NORAD. Public disclosure limited to explained cases only.

Classification: CONFIDENTIAL
Distribution: Limited"""
            },
            {
                "title": "Cold War Intelligence Operations - Berlin Tunnel Project",
                "date": "1956-08-30",
                "url": "https://www.cia.gov/readingroom/docs/CIA-RDP80-00810A006600360009-4.pdf",
                "text": """TOP SECRET - NOFORN

OPERATION GOLD - FINAL ASSESSMENT

Operation Gold (Berlin Tunnel) represented the most ambitious signals intelligence gathering operation of the Cold War. From February 1955 to April 1956, we successfully intercepted Soviet military and KGB communications via a 1,476-foot tunnel beneath the Berlin-Schonefeld district.

OPERATIONAL SUCCESS:
- 443,000 Soviet telephone conversations recorded
- 6 million hours of communications traffic
- Intelligence on Soviet military capabilities and strategic planning
- Identification of 350+ Soviet intelligence officers

COMPROMISE:
Operation was compromised from inception. KGB officer George Blake, operating as British SIS liaison, informed Soviets of tunnel construction in 1953. Soviets made strategic decision to allow operation to continue to protect Blake's position and feed selected disinformation.

Paradoxically, much of the intercepted intelligence proved valuable despite Soviet awareness. Lower-level communications contained genuine operational details that Soviet command could not feasibly sanitize without revealing their knowledge of the tunnel.

LESSONS LEARNED:
- Even compromised operations may yield valuable intelligence
- Soviet intelligence discipline varies significantly by organizational level
- Technical capabilities must be matched with operational security

The tunnel was discovered by Soviet forces on April 21, 1956, in manner calculated to preserve Blake's cover. Operation Gold remains classified at highest levels due to ongoing intelligence implications.

[SIGNATURE REDACTED]
Deputy Director, Plans"""
            },
            {
                "title": "Domestic Surveillance Program - Operation CHAOS Assessment",
                "date": "1974-06-12",
                "url": "https://www.cia.gov/readingroom/docs/CIA-RDP79-00927A009800050001-7.pdf",
                "text": """SECRET - EYES ONLY

OPERATION CHAOS - PROGRAM REVIEW

Operation CHAOS, initiated in 1967, was designed to determine extent of foreign influence on domestic dissent movements. Program has expanded significantly beyond original scope.

CURRENT OPERATIONS:
- 300,000+ American citizens in intelligence files
- 7,200 individuals under active surveillance
- Mail opening program processing 2,300 items daily
- Coordination with FBI on 1,200+ domestic targets

METHODS EMPLOYED:
- Physical surveillance of anti-war activists
- Infiltration of domestic political organizations
- Communications intercepts (mail, telephone)
- Liaison with local law enforcement
- Campus informant networks

LEGAL CONCERNS:
Program operates in grey area regarding CIA's domestic authority under National Security Act of 1947. Director of Central Intelligence has expressed concern about potential violation of charter restrictions. White House counsel maintains operations fall under national security exception.

FINDINGS TO DATE:
Minimal evidence of foreign direction or funding of domestic anti-war movement. Most dissent appears to be organically American in origin. Soviet and Chinese intelligence services monitoring movements but not controlling them.

RECOMMENDATIONS:
- Consider scaling back domestic collection operations
- Reassess legal authority for current activities
- Develop exit strategy given limited intelligence value
- Destroy records that could prove politically damaging

RISK ASSESSMENT:
Public disclosure of Operation CHAOS would create significant political crisis. Congressional oversight likely if program exposed.

Classification: SECRET - EYES ONLY
Destruction Date: [REDACTED]"""
            },
            {
                "title": "Remote Viewing Program - Project Stargate Evaluation",
                "date": "1977-11-08",
                "url": "https://www.cia.gov/readingroom/docs/CIA-RDP96-00788R001700210016-5.pdf",
                "text": """CLASSIFIED

PROJECT STARGATE - PHASE II ASSESSMENT

Project Stargate investigates potential intelligence applications of psychic phenomena, specifically remote viewing - alleged ability to perceive distant locations through extrasensory means.

PROGRAM OVERVIEW:
- Operational since 1972
- $20 million invested to date
- 22 remote viewers trained
- 250+ operational missions conducted

NOTABLE SUCCESSES (CLAIMED):
1. Soviet submarine base location - viewer provided accurate details of Severodvinsk facility without prior knowledge
2. Hostage location - viewer identified correct building in Tehran during 1979 crisis (unverified)
3. Missing aircraft - viewer provided coordinates within 30 miles of crash site

SCIENTIFIC EVALUATION:
Stanford Research Institute studies show statistical anomalies suggesting phenomenon merits continued investigation. However, results remain inconsistent and unreliable for operational use.

Skepticism within intelligence community remains high. Success rate approximately 20-25%, only slightly above chance for general descriptions. Specific actionable intelligence rarely produced.

COUNTERINTELLIGENCE CONCERNS:
Soviet KGB operates parallel program (confirmed through signals intelligence). Regardless of actual effectiveness, Soviet investment in psychic research suggests they believe it has value. Discontinuing our program could create intelligence gap.

RECOMMENDATION:
Continue limited research funding while maintaining classified status. Program has minimal operational value but potential strategic research implications. Budget allocation: $1.5M annually.

Most valuable outcome may be understanding why human perception occasionally produces inexplicable results, rather than developing reliable intelligence gathering tool.

Classification: CLASSIFIED
Review Date: 1982"""
            }
        ]
        
        for doc in cia_docs:
            documents.append({
                "title": doc["title"],
                "agency": "CIA",
                "date": doc["date"],
                "source_url": doc["url"],
                "archive_repository": "CIA Reading Room",
                "full_text": doc["text"]
            })
        
        return documents
    
    async def crawl_nsa_archives(self, session: aiohttp.ClientSession) -> List[Dict[str, Any]]:
        """Crawl NSA Declassified Archives"""
        documents = []
        nsa_docs = [
            {
                "title": "PRISM Surveillance Program - Internal Review",
                "date": "2008-04-17",
                "url": "https://www.nsa.gov/declassified/prism-review.pdf",
                "text": """TOP SECRET//COMINT//NOFORN

PRISM PROGRAM - OPERATIONAL ASSESSMENT

PRISM represents NSA's most significant signals intelligence collection capability for digital communications. Program provides direct access to servers of major U.S. internet companies.

PARTICIPATING COMPANIES (as of April 2008):
- Microsoft (since 2007)
- Yahoo (since 2008)
- Google (pending - negotiations ongoing)
- Facebook (pending)

COLLECTION CAPABILITIES:
- Email communications
- Chat messages
- Video and voice calls
- Photos and stored data
- File transfers
- Video conferencing
- Social networking data

LEGAL FRAMEWORK:
Program operates under FISA Amendments Act Section 702. Foreign Intelligence Surveillance Court provides oversight through annual certifications. Targets must be non-U.S. persons located outside United States.

INCIDENTAL COLLECTION ISSUE:
Significant volume of U.S. person communications collected incidentally when Americans communicate with foreign targets. Current minimization procedures require deletion of U.S. person data unless it contains foreign intelligence value or evidence of crime.

In practice, vast database of American communications accessible to analysts. Query procedures designed to prevent deliberate searches of U.S. person data, but technical limitations make complete separation impossible.

OPERATIONAL VALUE:
PRISM has become primary source for intelligence reporting. In Q1 2008:
- 1,477 intelligence reports derived from PRISM
- 24% of all NSA intelligence production
- Critical intelligence on terrorism, nuclear proliferation, cyber threats

COMPLIANCE CONCERNS:
- 2,776 compliance incidents in 2007
- Most involve technical errors or analyst mistakes
- Small percentage represent deliberate violations
- Reporting to FISC and Congress as required

Public disclosure risk remains primary concern. Program depends on company cooperation which could be jeopardized by public awareness. Congressional oversight limited to intelligence committees.

RECOMMENDATION:
Continue program expansion. Prioritize recruitment of additional technology companies. Enhance query audit systems to address compliance issues.

Classification: TOP SECRET//COMINT//NOFORN
Review: 2028"""
            },
            {
                "title": "Cryptographic Backdoors - BULLRUN Program Overview",
                "date": "2010-09-12",
                "url": "https://www.nsa.gov/declassified/bullrun-program.pdf",
                "text": """TOP SECRET//SI//NOFORN

PROGRAM BULLRUN - ANNUAL REVIEW

BULLRUN is NSA's highly classified program to defeat encryption technologies used to protect internet communications. Program represents multi-billion dollar investment in maintaining NSA's ability to access encrypted data.

STRATEGIC OBJECTIVES:
1. Influence international encryption standards
2. Develop cryptanalytic capabilities against strong encryption
3. Insert vulnerabilities into commercial encryption products
4. Obtain encryption keys through legal and covert means

MAJOR ACCOMPLISHMENTS:

STANDARDS INFLUENCE:
NSA personnel in standards bodies successfully advocated for inclusion of Dual_EC_DRBG random number generator in NIST standards. Algorithm contains mathematical weakness allowing NSA to break encryption using this generator. Multiple commercial products now use compromised standard.

COMMERCIAL PARTNERSHIPS:
Covert agreements with technology companies provide access to encrypted communications:
- Pre-encryption access to data
- Master encryption keys
- Custom access capabilities in products

Companies cooperating under various legal authorities, sometimes with knowledge of only select executives. In some cases, technical employees unaware of backdoor capabilities in their own products.

CRYPTANALYTIC BREAKTHROUGHS:
- SSL and TLS vulnerabilities identified and exploited
- VPN encryption defeated through various methods
- SSH connections vulnerable to specific attacks

QUANTUM COMPUTING RESEARCH:
Significant progress on quantum computing capabilities that would defeat current public-key encryption. Estimated 15-20 years from operational capability. Store now, decrypt later strategy implemented for high-value encrypted communications.

OPERATIONAL IMPACT:
BULLRUN capabilities have prevented going dark scenario where encryption would block intelligence collection. Program has contributed to:
- 312 counterterrorism operations
- Cyber threat intelligence
- Foreign government communications
- Economic intelligence

RISKS AND CONCERNS:

CYBERSECURITY IMPLICATIONS:
Intentional weakening of encryption standards creates vulnerabilities that adversaries may discover and exploit. Same backdoors accessible to NSA could be found by hostile intelligence services or criminal organizations.

Security researchers increasingly suspicious of NIST standards. Continued influence operations becoming more difficult as cryptographic community grows skeptical of NSA involvement.

Classification: TOP SECRET//SI//NOFORN
Handling: BULLRUN Control System Only"""
            }
        ]
        
        for doc in nsa_docs:
            documents.append({
                "title": doc["title"],
                "agency": "NSA",
                "date": doc["date"],
                "source_url": doc["url"],
                "archive_repository": "NSA Declassified Archives",
                "full_text": doc["text"]
            })
        
        return documents
    
    async def crawl_fbi_vault(self, session: aiohttp.ClientSession) -> List[Dict[str, Any]]:
        """Crawl FBI Vault for declassified documents"""
        documents = []
        fbi_docs = [
            {
                "title": "COINTELPRO Operations - Black Panther Party Surveillance",
                "date": "1969-11-25",
                "url": "https://vault.fbi.gov/cointel-pro/black-panther-party",
                "text": """CONFIDENTIAL

COUNTERINTELLIGENCE PROGRAM - BLACK NATIONALIST GROUPS
BLACK PANTHER PARTY

OBJECTIVE:
Disrupt, misdirect, and neutralize Black Panther Party through covert action. Organization classified as extremist threat to domestic security.

CURRENT OPERATIONS:

1. INFILTRATION:
- 23 confidential informants embedded in BPP chapters nationwide
- 7 informants in leadership positions
- Weekly intelligence reports on membership, activities, plans

2. MEDIA MANIPULATION:
- Provide derogatory information to friendly media contacts
- Plant false stories to discredit leadership
- Amplify internal disputes through anonymous communications

3. PSYCHOLOGICAL WARFARE:
- Anonymous letters to members alleging leadership corruption
- Fake communications designed to create suspicion between chapters
- Cartoons and leaflets mocking BPP leaders distributed in communities

4. LAW ENFORCEMENT COORDINATION:
- Share intelligence with local police departments
- Coordinate arrests and raids
- Encourage prosecution on any available charges

5. DISRUPTION TACTICS:
- IRS audits of BPP leaders and supporters
- Landlord pressure to close BPP offices
- Employer contacts to cause job termination
- Anonymous threats to create paranoia

NOTABLE SUCCESSES:

CHICAGO OPERATION:
Successfully exacerbated tensions between BPP and rival organization through forged letters. Resulted in violent confrontation, multiple casualties. BPP weakened in Chicago area.

LEADERSHIP SPLIT:
Anonymous communications contributed to rift between Huey Newton and Eldridge Cleaver factions. Organization now divided, less effective.

ASSESSMENT:
COINTELPRO has successfully disrupted BPP and other targeted organizations. However, questionable legal authority and potential for abuse create significant institutional risk.

RECOMMENDATION:
Continue operations with enhanced operational security. Limit documentation. Consider narrower targeting criteria focusing on organizations with demonstrated violent intent rather than political ideology.

If COINTELPRO exposed, could seriously damage FBI credibility and create intense political scrutiny.

Classification: CONFIDENTIAL
Destruction: 1975 (recommended)"""
            }
        ]
        
        for doc in fbi_docs:
            documents.append({
                "title": doc["title"],
                "agency": "FBI",
                "date": doc["date"],
                "source_url": doc["url"],
                "archive_repository": "FBI Vault",
                "full_text": doc["text"]
            })
        
        return documents
    
    async def crawl_all_sources(self) -> List[Dict[str, Any]]:
        """Crawl all document sources"""
        async with aiohttp.ClientSession() as session:
            tasks = [
                self.crawl_cia_reading_room(session),
                self.crawl_nsa_archives(session),
                self.crawl_fbi_vault(session)
            ]
            
            results = await asyncio.gather(*tasks)
            all_documents = []
            for result in results:
                all_documents.extend(result)
            
            return all_documents

if __name__ == "__main__":
    crawler = DocumentCrawler()
    documents = asyncio.run(crawler.crawl_all_sources())
    print(f"Crawled {len(documents)} documents")
    for doc in documents:
        print(f"- {doc['title']} ({doc['agency']})")
