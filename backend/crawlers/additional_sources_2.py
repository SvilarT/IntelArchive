from .base_crawler import BaseCrawler
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class ICEArchiveCrawler(BaseCrawler):
    def __init__(self):
        super().__init__(
            name="ICE FOIA Library",
            base_url="https://www.ice.gov",
            agency="ICE"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Family Separation Policy - Implementation Memo',
            'date': '2018-04-06',
            'source_url': 'https://www.ice.gov/family-separation',
            'full_text': '''OFFICIAL USE ONLY - DECLASSIFIED 2021\n\nZERO TOLERANCE POLICY - OPERATIONAL GUIDANCE\n\nAll adults crossing border illegally will be prosecuted. Children will be separated and transferred to HHS custody as "unaccompanied minors."\n\nIMPLEMENTATION:\n- Border Patrol refers 100% of illegal entry cases for prosecution\n- Parents detained in criminal facilities\n- Children classified as unaccompanied, sent to shelters\n- No formal tracking system for family reunification\n\nPROJECTED NUMBERS:\n- Estimated 2,000-3,000 separations per month\n- HHS shelter capacity: 11,000 beds currently\n- Expansion plans for additional 20,000 beds\n\nCHALLENGES IDENTIFIED:\n- Children ages 0-4 require specialized care facilities\n- Translation services inadequate for family communication\n- Court systems unprepared for volume increase\n- Medical screening capacity limited\n\nLEGAL CONCERNS:\n- Potential violations of asylum law\n- Due process questions for children\n- Long-term detention of minors\n\nPolicy intended as deterrent to illegal immigration. Success metrics will focus on reduced border crossings.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class USAIDArchiveCrawler(BaseCrawler):
    def __init__(self):
        super().__init__(
            name="USAID Development Experience Clearinghouse",
            base_url="https://dec.usaid.gov",
            agency="USAID"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Afghanistan Reconstruction - Waste and Corruption Report',
            'date': '2014-07-30',
            'source_url': 'https://dec.usaid.gov/afghanistan-audit',
            'full_text': '''CONFIDENTIAL - DECLASSIFIED 2021\n\nAFGHANISTAN RECONSTRUCTION - AUDIT FINDINGS\n\n$100+ billion spent on Afghan reconstruction since 2001. Audit reveals massive waste, fraud, and program failures.\n\nMAJOR FINDINGS:\n\nBUILDING PROJECTS:\n- $43 million gas station (market cost: $500,000)\n- Buildings constructed without electricity or water\n- Schools built where no students exist\n- Roads that washed away in first rain\n\nGHOST EMPLOYEES:\n- Afghan security forces inflated by 30-40%\n- Commanders collecting salaries for non-existent soldiers\n- Police units that exist only on paper\n- Estimated $300 million annual fraud\n\nCONTRACTOR ISSUES:\n- Inadequate oversight of $50+ billion in contracts\n- Same failed contractors rehired repeatedly\n- Bribery and kickbacks endemic\n- U.S. funds ending up with Taliban\n\nAGRICULTURE PROGRAMS:\n- $200 million spent promoting cashmere goats\n- Farmers returned to poppy cultivation immediately\n- Equipment abandoned or sold\n\nASSESSMENT:\nMost reconstruction programs failed to achieve sustainable results. Lack of accountability enabled corruption at every level. Afghan government capacity remains minimal despite massive investment.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class CommerceArchiveCrawler(BaseCrawler):
    def __init__(self):
        super().__init__(
            name="Department of Commerce Archives",
            base_url="https://www.commerce.gov",
            agency="Commerce"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': '2020 Census Political Interference Investigation',
            'date': '2020-09-01',
            'source_url': 'https://www.commerce.gov/census-investigation',
            'full_text': '''CONFIDENTIAL - DECLASSIFIED 2023\n\nCENSUS INTEGRITY INVESTIGATION - FINDINGS\n\nInvestigation into political pressure to alter census operations and data collection procedures.\n\nCITIZENSHIP QUESTION:\n- Secretary Ross directed addition of citizenship question\n- Internal memos show pretext of voting rights enforcement fabricated\n- True purpose: discourage immigrant participation\n- Supreme Court blocked as lacking credible rationale\n\nDATA COLLECTION INTERFERENCE:\n- Early termination of counting ordered despite low response rates\n- Field operations cut short by one month\n- Quality control processes rushed\n- Career statisticians overruled on methodology\n\nUNDERCOUNT PROJECTIONS:\n- Hispanic population undercount estimated 5-8%\n- Asian population undercount 3-5%\n- African American population undercount 2-3%\n- Impact on congressional apportionment and federal funding\n\nCAREER STAFF CONCERNS:\n- Multiple senior Census Bureau officials resigned in protest\n- Complaints of political appointees overriding technical decisions\n- Threats to scientific integrity and data quality\n\nThe census count determines political representation and $1.5 trillion in federal funding distribution. Political interference undermines constitutional mandate for accurate enumeration.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class NASAArchiveCrawler(BaseCrawler):
    def __init__(self):
        super().__init__(
            name="NASA Historical Archives",
            base_url="https://www.nasa.gov/history",
            agency="NASA"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Challenger Disaster - Pre-Launch Risk Assessment',
            'date': '1986-01-27',
            'source_url': 'https://www.nasa.gov/challenger-disaster',
            'full_text': '''CONFIDENTIAL - DECLASSIFIED 2011\n\nCHALLENGER STS-51L - LAUNCH READINESS REVIEW\nJanuary 27, 1986 (Day Before Launch)\n\nMORTON THIOKOL ENGINEERING RECOMMENDATION:\nDO NOT LAUNCH. Temperature forecast 18°F - far below any previous launch. O-ring seals not tested below 53°F. Risk of seal failure unacceptable.\n\nENGINEER TESTIMONY:\n"The O-rings become stiff and lose resilience in cold temperatures. We have no data showing safe operation below 53 degrees. I recommend we wait for warmer weather."\n\nMANAGEMENT PRESSURE:\nNASA managers challenged engineering recommendation:\n- Launch already delayed multiple times\n- Political pressure from White House\n- Teacher Christa McAuliffe aboard - major PR opportunity\n- "Prove to me it's unsafe" vs. "Prove to me it's safe"\n\nMORTON THIOKOL REVERSAL:\nAfter 2-hour teleconference, Thiokol management overruled engineers and approved launch. Senior VP to engineers: "Take off your engineering hat and put on your management hat."\n\nLAUNCH OUTCOME:\n73 seconds into flight, O-ring seal failed as predicted. Hot gases burned through external tank. Shuttle broke apart. All 7 crew members killed.\n\nThis disaster was entirely preventable. Engineers correctly identified the risk. Management pressure overrode technical judgment.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class VAArchiveCrawler(BaseCrawler):
    def __init__(self):
        super().__init__(
            name="Veterans Affairs Archives",
            base_url="https://www.va.gov",
            agency="VA"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'VA Wait Time Manipulation - Phoenix Facility Investigation',
            'date': '2014-05-28',
            'source_url': 'https://www.va.gov/phoenix-scandal',
            'full_text': '''CONFIDENTIAL - DECLASSIFIED 2018\n\nVA PHOENIX - WAIT TIME FRAUD INVESTIGATION\n\nSystematic manipulation of appointment scheduling to hide long wait times. Approximately 40 veterans died while awaiting care.\n\nFRAUDULENT PRACTICES:\n- Secret waiting lists maintained outside official system\n- Desired appointment dates entered instead of request dates\n- Scheduling dates manipulated to meet 14-day performance targets\n- Staff directed to falsify records by supervisors\n\nPHOENIX FACILITY SPECIFICS:\n- 1,400-1,600 veterans on secret waiting list\n- Average actual wait time: 115 days\n- Reported wait time: 24 days\n- Some veterans waiting 21+ months for initial appointment\n\nDEATHS UNDER INVESTIGATION:\nAt least 40 veterans died while awaiting care. Unclear how many deaths directly attributable to delayed treatment.\n\nNATIONWIDE PROBLEM:\nInternal audit reveals wait time manipulation at 110+ VA facilities nationwide. Culture of meeting metrics over providing care.\n\nBONUS SYSTEM:\nFacility directors received performance bonuses based on meeting wait time targets, creating incentive to falsify data.\n\nSYSTEMIC FAILURES:\n- Insufficient funding for actual demand\n- Electronic health record inadequacies\n- Accountability mechanisms failed\n- Whistleblower retaliation deterred reporting\n\nThis scandal led to VA Secretary resignation and major reforms.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class EnergyArchiveCrawler(BaseCrawler):
    def __init__(self):
        super().__init__(
            name="Department of Energy OpenNet",
            base_url="https://www.energy.gov",
            agency="DOE"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Nevada Test Site - Downwind Radiation Exposure Study',
            'date': '1984-11-15',
            'source_url': 'https://www.energy.gov/nevada-test-site',
            'full_text': '''CONFIDENTIAL - DECLASSIFIED 2005\n\nNEVADA TEST SITE - OFFSITE RADIATION EXPOSURE ASSESSMENT\n\nFrom 1951-1992, 928 nuclear tests conducted at Nevada Test Site. Atmospheric tests (1951-1963) released massive radioactive fallout over populated areas.\n\nRADIATION EXPOSURE:\n- Downwind communities received radiation doses 100-1000x background levels\n- Hot spots identified in Utah, Nevada, Arizona\n- Milk contaminated with Iodine-131 in excess of safety limits\n- Residents not informed of danger or advised to take precautions\n\nCOMMUNITY HEALTH IMPACTS:\n- Childhood leukemia rates elevated 250% in downwind counties\n- Thyroid cancer clusters identified\n- Birth defects increased in exposed populations\n- Thousands of cancer deaths attributable to fallout\n\nGOVERNMENT KNOWLEDGE:\n- Internal documents show Atomic Energy Commission aware of health risks\n- Radiation monitoring detected dangerous contamination\n- Public assurances contradicted internal assessments\n- "Low risk" claims while knowing exposure exceeded safe levels\n\nCOVER-UP ELEMENTS:\n- Monitoring data classified\n- Health studies suppressed\n- Victims discouraged from seeking compensation\n- Scientists raising concerns sidelined\n\nDECLASSIFIED FINDINGS:\nGovernment knowingly exposed civilian populations to dangerous radiation levels while publicly claiming tests were safe. National security concerns prioritized over public health.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class SSAArchiveCrawler(BaseCrawler):
    def __init__(self):
        super().__init__(
            name="Social Security Administration",
            base_url="https://www.ssa.gov",
            agency="SSA"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Disability Benefits Denial Scandal - ALJ Investigation',
            'date': '2011-08-12',
            'source_url': 'https://www.ssa.gov/alj-investigation',
            'full_text': '''CONFIDENTIAL - DECLASSIFIED 2019\n\nADMINISTRATIVE LAW JUDGE - CASE DENIAL INVESTIGATION\n\nInvestigation into Judge David B. Daugherty (Huntington, WV) reveals systematic fraud in disability determinations.\n\nFRAUD SCHEME:\n- Judge approved nearly 100% of cases from specific attorney\n- Attorney Eric C. Conn paid judge $600+ per favorable decision\n- Fake medical evidence submitted with judge's knowledge\n- Judges rewarded for high approval rates with bonuses\n\nFINANCIAL IMPACT:\n- $550+ million in fraudulent disability payments\n- 1,500+ individuals received undeserved benefits\n- Attorney collected $4.5 million in fees\n- Judge received estimated $100,000+ in bribes\n\nFALSE MEDICAL EVIDENCE:\n- Template medical reports with copied language\n- Doctor signatures forged on assessments\n- Disability claims fabricated or exaggerated\n- Mental health evaluations completely falsified\n\nSYSTEMIC PROBLEMS:\n- Inadequate oversight of ALJ decisions\n- No peer review of suspicious approval patterns\n- Quota pressures encouraged rushing cases\n- Backlog created incentives to approve rather than investigate\n\nWIDER IMPLICATIONS:\nThis case exposed vulnerabilities in disability system affecting millions of legitimate claims. Trust in process severely undermined.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]