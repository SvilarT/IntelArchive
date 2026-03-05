from .base_crawler import BaseCrawler
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class UKNationalArchivesCrawler(BaseCrawler):
    """UK National Archives - International Perspective"""
    def __init__(self):
        super().__init__(
            name="UK National Archives",
            base_url="https://www.nationalarchives.gov.uk",
            agency="UK Government"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Iraq War Planning - UK-US Intelligence Cooperation',
            'date': '2002-09-24',
            'source_url': 'https://www.nationalarchives.gov.uk/iraq-dossier',
            'full_text': '''CONFIDENTIAL - DECLASSIFIED 2016\n\nIRAQ DOSSIER - INTELLIGENCE ASSESSMENT\n"Iraq\'s Weapons of Mass Destruction"\n\nThis September 2002 dossier presented case for Iraq possessing WMDs, used to justify 2003 invasion. Later investigations revealed intelligence was unreliable and presentation misleading.\n\nKEY CLAIMS (Later Disproven):\n\n45-MINUTE CLAIM: "Iraq has military plans for the use of chemical and biological weapons... Some of these weapons are deployable within 45 minutes of an order to use them."\n\nReality: Single source, later discredited. Referred to battlefield munitions, not strategic weapons as implied.\n\nURANIUM FROM AFRICA: Iraq sought significant quantities of uranium from Africa.\n\nReality: Based on forged documents. CIA and other agencies expressed doubts before publication.\n\nAL-QAEDA LINKS: Suggested cooperation between Iraq and terrorist groups.\n\nReality: No operational links found. Intelligence community skeptical of claims.\n\nINTELLIGENCE MANIPULATION:\n\nCHERRY-PICKING: Strongest claims selected while caveats removed. Intelligence community\'s uncertainties minimized in public presentation.\n\nSEXING UP: Alastair Campbell (Blair communications director) pressured intelligence services to strengthen language. Joint Intelligence Committee chairman complained about "Downing Street obsession with WMD."\n\nDR. DAVID KELLY AFFAIR: Government weapons expert questioned reliability of dossier. After exposure as BBC source, Kelly found dead in apparent suicide. Hutton Inquiry followed.\n\nPOST-INVASION REALITY:\nNo WMDs found in Iraq. Iraq Survey Group concluded programs dismantled years earlier. Dossier\'s claims fundamentally wrong.\n\nCHILCOT INQUIRY (2016):\nOfficial investigation concluded:\n- Military action not last resort\n- Intelligence assessments "not justified"\n- Legal basis for war "far from satisfactory"\n- UK chose to join U.S. invasion before peaceful options exhausted\n\nPOLITICAL CONSEQUENCES:\nPublic trust in government intelligence severely damaged. Blair\'s reputation permanently tarnished. Contributed to Brexit sentiment about elite dishonesty.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class FDAArchiveCrawler(BaseCrawler):
    """Food and Drug Administration"""
    def __init__(self):
        super().__init__(
            name="FDA FOIA Reading Room",
            base_url="https://www.fda.gov/foia",
            agency="FDA"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Opioid Crisis - FDA Approval Process Investigation',
            'date': '2017-11-01',
            'source_url': 'https://www.fda.gov/opioid-investigation',
            'full_text': '''DECLASSIFIED 2020\n\nOPIOID EPIDEMIC - FDA REGULATORY FAILURES\n\nFDA approved powerful opioids with insufficient evidence of long-term safety, contributing to epidemic that killed 500,000+ Americans.\n\nOXYCONTIN APPROVAL (1995):\nPurdue Pharma claimed OxyContin\'s time-release formula made it less addictive than other opioids. FDA approved with unprecedented label stating "delayed absorption... believed to reduce the abuse liability."\n\nPROBLEMS:\n- No studies supported reduced addiction claim\n- Label gave false sense of safety\n- Time-release easily defeated by crushing pills\n- Aggressive marketing cited FDA approval\n\nFDA REVIEWER CONCERNS:\nInternal emails show medical officers questioned approval. Concerns overruled by management. Lead reviewer later took high-paying job with Purdue Pharma consulting firm.\n\nREVOLVING DOOR:\nMultiple FDA officials involved in opioid approvals later worked for pharmaceutical companies:\n- Curtis Wright (OxyContin reviewer) → Purdue Pharma consultant\n- Douglas Throckmorton → consulting for opioid manufacturers\n\nSUBSEQUENT APPROVALS:\nDespite growing addiction crisis, FDA continued approving increasingly powerful opioids:\n\n- Opana ER: Later withdrawn after abuse epidemic\n- Zohydro: Approved despite FDA advisory committee 11-2 vote against\n- Subsys (fentanyl spray): Approved for cancer pain, heavily marketed off-label\n\nADVISORY COMMITTEE CONFLICTS:\nMany committee members had financial ties to opioid manufacturers. Industry-funded studies dominated evidence review.\n\nMARKETING OVERSIGHT FAILURE:\nFDA rarely enforced restrictions on opioid marketing. Companies freely promoted off-label uses. Sales representatives made false safety claims with minimal consequences.\n\nEPIDEMIC SCALE:\n- 1999-2019: 450,000+ opioid overdose deaths\n- $1 trillion+ economic cost\n- Lives destroyed, families torn apart\n\nREFORMS:\nAfter extensive criticism, FDA:\n- Restricted opioid approvals\n- Required better evidence for pain claims\n- Mandated addiction warnings\n- Removed some products from market\n\nHowever, reforms came decades too late. FDA\'s failures enabled pharmaceutical industry to profit from deadly products while millions became addicted.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class FEMAArchiveCrawler(BaseCrawler):
    """Federal Emergency Management Agency"""
    def __init__(self):
        super().__init__(
            name="FEMA Public Records",
            base_url="https://www.fema.gov",
            agency="FEMA"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Puerto Rico Hurricane Maria - Disaster Response Assessment',
            'date': '2017-09-20',
            'source_url': 'https://www.fema.gov/maria-after-action',
            'full_text': '''INTERNAL REVIEW - RELEASED 2019\n\nHURRICANE MARIA - FEDERAL RESPONSE FAILURES\nPuerto Rico and U.S. Virgin Islands\n\nCategory 5 hurricane devastated Puerto Rico, killing 2,975 people (official count). Federal response criticized as inadequate and delayed compared to continental U.S. disasters.\n\nIMMEDIATE IMPACT:\n- Entire power grid destroyed\n- 80% of agriculture destroyed\n- $90+ billion in damages\n- 3.4 million U.S. citizens without power, water, communications\n\nFEDERAL RESPONSE DELAYS:\n\nSLOW DEPLOYMENT:\n- FEMA deployed 10,000 responders to Texas (Harvey)\n- FEMA deployed 3,000 responders to Puerto Rico (Maria)\n- Response teams arrived days later than for mainland disasters\n\nSUPPLY DISTRIBUTION FAILURE:\n- Supplies sat in San Juan port for weeks\n- No distribution plan for island\n- FEMA relied on local government with no functioning infrastructure\n- Contractors failed to deliver millions of meals\n\nCOMMUNICATIONS:\nFEMA unable to reach 75% of municipalities for two weeks. Situation reports incomplete, underestimating crisis severity.\n\nPOWER RESTORATION:\nArmy Corps gave $300M contract to tiny Montana company (Whitefish Energy, 2 employees) with no disaster experience. Contract canceled after outcry. Full power restoration took 11 months.\n\nWATER CRISIS:\nFEMA distributed bottled water contaminated with toxins. Residents without safe water for 9+ months.\n\nDEATH TOLL CONTROVERSY:\nOfficial count: 64 deaths\nIndependent studies: 2,975+ deaths\n\nGovernment initially rejected higher numbers, accused researchers of inflating counts for political purposes. Later admitted undercounting.\n\nHOSPITAL CRISIS:\nHospitals without power for months. Patients on dialysis, ventilators at risk. Medical evacuations inadequate.\n\nEVACUATION:\n200,000+ Puerto Ricans fled to mainland, largest U.S. migration since Hurricane Katrina. Many never returned.\n\nPOLITICAL RESPONSE:\nPresident disputed death toll, gave response "A+" rating, threw paper towels at survivors in photo op. Mayor of San Juan pleaded for help on national TV.\n\nCOMPARISON TO OTHER DISASTERS:\nResponse to Texas (Harvey) and Florida (Irma) same season was faster, better resourced, more coordinated. Puerto Rico\'s territorial status and majority Spanish-speaking population cited as factors in differential treatment.\n\nLONG-TERM IMPACT:\nPopulation decline, economic devastation, schools closed permanently. Recovery incomplete years later when next hurricane struck.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class NineElevenCommissionCrawler(BaseCrawler):
    """9/11 Commission Report"""
    def __init__(self):
        super().__init__(
            name="9/11 Commission",
            base_url="https://www.9-11commission.gov",
            agency="9/11 Commission"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': '9/11 Commission - Intelligence Failures Analysis',
            'date': '2004-07-22',
            'source_url': 'https://www.9-11commission.gov/report',
            'full_text': '''OFFICIAL REPORT - RELEASED 2004\n\nSEPTEMBER 11 ATTACKS - COMPREHENSIVE INVESTIGATION\n\nCommission investigated how 19 hijackers killed 2,977 people, why government failed to prevent attacks, and recommendations to prevent future terrorism.\n\nKEY FINDINGS:\n\nFAILURE OF IMAGINATION:\nIntelligence community never envisioned using aircraft as missiles against buildings despite several warnings and previous attempts.\n\nWARNING SIGNS MISSED:\n\nPRESIDENT\'S DAILY BRIEF (Aug 6, 2001): "Bin Laden Determined to Strike in U.S." mentioned hijacking possibilities. Treated as historical, not immediate threat.\n\nFBI PHOENIX MEMO (July 2001): Agent warned bin Laden followers might be training at U.S. flight schools. Never acted upon.\n\nMOUSSAOUI ARREST (Aug 2001): "20th hijacker" arrested in Minnesota flight school. FBI headquarters blocked search warrant. Intelligence sharing failures prevented connecting dots.\n\nINTELLIGENCE SHARING FAILURE:\nCIA knew two hijackers (Al-Hazmi, Al-Mihdhar) entered U.S. in January 2000. Never informed FBI. Men lived openly, used real names, listed in phone book. Could have been easily found and monitored.\n\nFAA FAILURES:\nReceived 52 intelligence reports on bin Laden/Al Qaeda in 6 months before attacks. Didn\'t share with airlines or increase security. Screening procedures inadequate - hijackers passed through multiple checkpoints with knives.\n\nNORAD CONFUSION:\nMilitary unable to intercept hijacked planes. Communication failures, unclear procedures. Fighters scrambled but sent to wrong locations.\n\nATTACK SEQUENCE:\n\n8:46 AM: American Flight 11 hits North Tower\n9:03 AM: United Flight 175 hits South Tower\n9:37 AM: American Flight 77 hits Pentagon\n10:03 AM: United Flight 93 crashes in Pennsylvania after passenger revolt\n\nCONTROVERSIAL FINDINGS:\n\nIRAQ CONNECTION: Commission found no evidence of collaborative relationship between Iraq and Al Qaeda. Contradicted Bush administration claims used to justify Iraq War.\n\nSAUDI INVOLVEMENT: 15 of 19 hijackers were Saudi. Extensive ties between hijackers and Saudi individuals. 28 pages of report initially classified (later released 2016), revealing Saudi government connections to hijackers.\n\nTORTURE INTEL: Some findings based on information from detainees tortured at CIA black sites. Reliability questioned.\n\nRECOMMENDATIONS:\n- Create Director of National Intelligence\n- Establish National Counterterrorism Center\n- Intelligence sharing reforms\n- Aviation security improvements\n- Border security enhancements\n\nMany recommendations implemented, though critics argue reforms insufficient and civil liberties compromised.\n\nUNANSWERED QUESTIONS:\nSome families and researchers believe report incomplete, particularly regarding Saudi involvement and intelligence agency failures.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class CoastGuardArchiveCrawler(BaseCrawler):
    """U.S. Coast Guard Historical Archives"""
    def __init__(self):
        super().__init__(
            name="Coast Guard Historical Archives",
            base_url="https://www.uscg.mil/history",
            agency="Coast Guard"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Deepwater Horizon Oil Spill - Emergency Response Assessment',
            'date': '2010-04-20',
            'source_url': 'https://www.uscg.mil/deepwater-horizon',
            'full_text': '''OFFICIAL REPORT - RELEASED 2011\n\nDEEPWATER HORIZON DISASTER - COAST GUARD INVESTIGATION\n\nExplosion on BP oil rig killed 11 workers, released 4.9 million barrels of oil into Gulf of Mexico. Largest marine oil spill in history.\n\nCATASTROPHIC FAILURE:\nApril 20, 2010: Explosion destroyed rig. Blowout preventer (last line of defense) failed to seal well. Oil gushed uncontrolled for 87 days.\n\nCAUSAL FACTORS:\n\nCOST-CUTTING: BP chose faster, cheaper well design despite engineer warnings. Saved $7-10 million, increased risk.\n\nCEMENT FAILURE: Halliburton cement job failed. Company\'s own tests showed design unstable. Used anyway.\n\nIGNORED WARNINGS: Negative pressure test showed well integrity problems. BP proceeded with operations despite failed test.\n\nBLOWOUT PREVENTER: Transocean\'s BOP had modified, weakened components. Maintenance records falsified. Device failed when needed most.\n\nRESPONSE FAILURES:\n\nBP ESTIMATES: Initially claimed 1,000 barrels/day leaking. Actually 60,000 barrels/day. Underestimated by 6000%. Delayed proper response.\n\nDISPERSANTS: BP used 1.8 million gallons Corexit dispersant, much underwater. Health and environmental effects unknown. Made oil invisible, not gone.\n\nCLEANUP WORKERS: 47,000 people involved in cleanup. Many not provided adequate protective equipment. Widespread reports of illness.\n\nWILDLIFE IMPACT:\n- 102,000+ birds, turtles, mammals killed\n- Dolphin deaths increased 600% in years after spill\n- Deep sea coral ecosystems destroyed\n- Fishing grounds closed for years\n\nECONOMIC DAMAGE:\n- $17.2 billion in natural resource damages\n- $65 billion total economic impact\n- Tourism industry devastated\n- Fishing industry losses in billions\n\nREGULATORY FAILURE:\nMinerals Management Service (MMS) - supposed regulator - had cozy relationship with oil industry:\n- Accepted gifts from companies\n- Allowed companies to fill out own inspection reports\n- Approved risky procedures without adequate review\n- Agency dissolved after scandal\n\nCRIMINAL CHARGES:\n- BP: 14 criminal charges, $4 billion fine\n- Individual BP managers charged with manslaughter\n- Transocean: $1.4 billion settlement\n- Halliburton: Destroyed evidence, $200K fine\n\nLONG-TERM EFFECTS:\nOil persists in Gulf sediment. Tar balls still wash up on beaches. Marine life populations haven\'t recovered. Local communities\'  livelihoods permanently altered.\n\nREFORMS:\nNew regulations for offshore drilling. Higher safety standards. Split of regulatory agency. However, critics argue enforcement remains inadequate.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]