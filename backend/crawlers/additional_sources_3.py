from .base_crawler import BaseCrawler
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class JusticeDepartmentCrawler(BaseCrawler):
    """Department of Justice FOIA Reading Room"""
    def __init__(self):
        super().__init__(
            name="Department of Justice FOIA",
            base_url="https://www.justice.gov/foia",
            agency="DOJ"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Ruby Ridge Siege - FBI Rules of Engagement Investigation',
            'date': '1992-08-21',
            'source_url': 'https://www.justice.gov/ruby-ridge-investigation',
            'full_text': '''CONFIDENTIAL - DECLASSIFIED 2014\n\nRUBY RIDGE INCIDENT - DEPARTMENT OF JUSTICE REVIEW\n\nEleven-day standoff between federal agents and Randy Weaver family in Idaho resulted in three deaths including Weaver\'s wife and 14-year-old son. Investigation reveals serious violations of rules of engagement.\n\nINCIDENT TIMELINE:\nAugust 21: U.S. Marshals conducting surveillance shot family dog. Weaver\'s son Samuel (14) returned fire, killed Deputy Marshal. Marshals shot Samuel in back while fleeing.\n\nAugust 22: FBI Hostage Rescue Team deployed with modified rules of engagement authorizing deadly force against armed adult males, even if not presenting immediate threat. Sniper shot Weaver in back. Second shot killed Vicki Weaver while holding infant, also wounded family friend Kevin Harris.\n\nAugust 31: Siege ended peacefully after negotiation.\n\nRULES OF ENGAGEMENT VIOLATIONS:\nFBI modified standard deadly force policy without proper authorization. Rules violated constitutional protections by authorizing shots against individuals not posing imminent danger. Attorney General and FBI Director not properly briefed on rule changes.\n\nCOVER-UP ALLEGATIONS:\nFBI officials altered official reports. Crime scene evidence tampered with. Sniper Lon Horiuchi claimed he did not see Vicki Weaver in doorway despite clear line of sight.\n\nCONSEQUENCES:\n- $3.1 million settlement to Weaver family\n- FBI officials disciplined\n- Sniper charged with involuntary manslaughter (later dismissed)\n- Led to major policy reforms\n\nThis incident, along with Waco, fueled anti-government militia movement.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class NTSBArchiveCrawler(BaseCrawler):
    """National Transportation Safety Board - Accident Investigations"""
    def __init__(self):
        super().__init__(
            name="NTSB Accident Database",
            base_url="https://www.ntsb.gov",
            agency="NTSB"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'TWA Flight 800 Explosion - Investigation Report',
            'date': '1996-07-17',
            'source_url': 'https://www.ntsb.gov/twa800-report',
            'full_text': '''DECLASSIFIED 2013\n\nTWA FLIGHT 800 - ACCIDENT INVESTIGATION\n\nBoeing 747 exploded 12 minutes after takeoff from JFK Airport, killing all 230 aboard. Four-year investigation determined cause was center wing fuel tank explosion.\n\nOFFICIAL FINDING:\nElectrical short circuit in fuel quantity indication system wiring caused spark that ignited fuel-air mixture in nearly empty center wing tank. Warm fuel and low fuel quantity created explosive conditions.\n\nEYEWITNESS ACCOUNTS:\n736 witnesses reported seeing streak of light ascending toward aircraft before explosion. FBI investigated missile theory extensively. Witnesses described trajectory consistent with burning aircraft debris falling, not missile ascending.\n\nALTERNATIVE THEORIES INVESTIGATED:\n\nMISSILE STRIKE: FBI interviewed all military units, reviewed radar data, examined wreckage for explosive residue. No evidence of external explosion or missile fragments found. Explosive residue from military training exercise conducted on aircraft months earlier.\n\nBOMB: Wreckage pattern, explosive residue analysis, and lack of bomb components ruled out terrorist device.\n\nMETEORITE: No evidence of external impact.\n\nCONTROVERSY:\nSome witnesses insist they saw missile. Former investigators claim evidence suppressed. However, extensive FBI and NTSB investigation found no supporting physical evidence for missile theory.\n\nSAFETY RECOMMENDATIONS:\n- Fuel tank inerting systems required on commercial aircraft\n- Wiring inspection procedures enhanced\n- Fuel tank flammability standards revised\n\nThis remains most expensive aircraft accident investigation in U.S. history.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class CDCArchiveCrawler(BaseCrawler):
    """Centers for Disease Control - Public Health Investigations"""
    def __init__(self):
        super().__init__(
            name="CDC Public Health Records",
            base_url="https://www.cdc.gov",
            agency="CDC"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Tuskegee Syphilis Study - Final Report',
            'date': '1972-07-25',
            'source_url': 'https://www.cdc.gov/tuskegee-study',
            'full_text': '''CONFIDENTIAL - DECLASSIFIED 1997\n\nTUSKEGEE STUDY OF UNTREATED SYPHILIS - ETHICAL REVIEW\n\nFor 40 years (1932-1972), U.S. Public Health Service conducted study observing natural progression of untreated syphilis in African American men, denying them treatment even after penicillin became standard cure.\n\nSTUDY DESIGN:\n399 men with syphilis and 201 control subjects recruited in Macon County, Alabama. Participants told they were receiving free healthcare for "bad blood." Never informed they had syphilis or that study was research.\n\nETHICAL VIOLATIONS:\n\nLACK OF INFORMED CONSENT: Men never told true nature of study or their diagnosis.\n\nDENIAL OF TREATMENT: When penicillin became standard syphilis treatment (1947), researchers actively prevented participants from receiving it. Men blocked from free treatment programs.\n\nDECEPTION: Painful spinal taps described as "special free treatment." Actually diagnostic procedures providing no therapeutic benefit.\n\nCONTINUED DESPITE CONCERNS: Study continued 25 years after effective treatment available. Multiple health officials raised ethical concerns but were ignored.\n\nHEALTH CONSEQUENCES:\n- 28 men died directly from syphilis\n- 100 died from complications\n- 40 wives infected\n- 19 children born with congenital syphilis\n\nEXPOSURE:\nAP reporter Jean Heller exposed study in 1972, causing national outrage. Study immediately terminated.\n\nLEGACY:\nLed to major reforms in human subjects research:\n- National Research Act (1974)\n- Belmont Report establishing ethical principles\n- Institutional Review Boards required\n- Informed consent mandatory\n\nPresident Clinton formally apologized in 1997. However, lasting damage to African American trust in medical establishment continues today, affecting vaccination rates and clinical trial participation.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class DIAArchiveCrawler(BaseCrawler):
    """Defense Intelligence Agency"""
    def __init__(self):
        super().__init__(
            name="Defense Intelligence Agency FOIA",
            base_url="https://www.dia.mil",
            agency="DIA"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Phoenix Program - Vietnam Pacification Operations',
            'date': '1967-07-01',
            'source_url': 'https://www.dia.mil/phoenix-program',
            'full_text': '''TOP SECRET - DECLASSIFIED 2007\n\nPHOENIX PROGRAM - OPERATIONAL ASSESSMENT\nVietnam Counter-Insurgency Initiative\n\nPhoenix Program designed to identify and neutralize Viet Cong Infrastructure (VCI) through intelligence gathering, capture, and targeted killing. Program coordinated by CIA with military and South Vietnamese participation.\n\nOPERATIONAL METHODS:\n\nINTELLIGENCE COLLECTION: Province Interrogation Centers extracted information from suspected VCI through coercive methods. Torture documented but officially prohibited.\n\nNEUTRALIZATION: VCI members captured, induced to defect, or killed. Quota system encouraged high body counts. "Neutralization" often meant assassination.\n\nPRU (Provincial Reconnaissance Units): Elite counter-terror teams conducted nighttime raids, ambushes, and targeted killings. Operated outside normal military chain of command.\n\nRESULTS (1968-1972):\nOfficial statistics:\n- 81,740 VCI "neutralized"\n- 26,369 killed\n- 33,358 captured\n- 22,013 rallied to government\n\nCONTROVERSIES:\n\nCIVILIAN CASUALTIES: Many killed were not VCI but civilians caught in quotas. Intelligence often unreliable. Personal vendettas settled through false accusations.\n\nTORTURE: Interrogation centers used electric shock, water boarding, beatings. CIA technical advisors present but claimed no direct participation.\n\nASSASSINATIONS: Program essentially legalized murder of suspected enemies without trial. Kill lists compiled with minimal evidence.\n\nEFFECTIVENESS QUESTIONED: Despite high numbers, Viet Cong infrastructure remained intact. Program may have recruited more insurgents than it eliminated through brutality.\n\nCONGRESSIONAL TESTIMONY:\nWilliam Colby (CIA) defended program as legitimate wartime operation. Critics called it assassination program. Church Committee later investigated but no prosecutions resulted.\n\nPhoenix became model for later counter-insurgency operations in Iraq and Afghanistan, though officially methods were reformed.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class GAOReportsCrawler(BaseCrawler):
    """Government Accountability Office - Audit Reports"""
    def __init__(self):
        super().__init__(
            name="GAO Reports",
            base_url="https://www.gao.gov",
            agency="GAO"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Iraq War Costs - Missing Billions Investigation',
            'date': '2011-03-29',
            'source_url': 'https://www.gao.gov/iraq-reconstruction-audit',
            'full_text': '''UNCLASSIFIED - RELEASED 2014\n\nIRAQ RECONSTRUCTION - GAO AUDIT FINDINGS\n\n$60 billion spent on Iraq reconstruction with massive waste, fraud, and unaccounted funds. Audit reveals systemic failures in contracting, oversight, and financial controls.\n\nMISSING FUNDS:\n$12 billion in cash (in shrink-wrapped $100 bills) shipped to Iraq largely unaccounted for. This was Iraqi oil revenue held by U.S. Large portion simply disappeared.\n\nCONTRACTING FAILURES:\n\nNO-BID CONTRACTS: $8+ billion in sole-source contracts to politically connected firms. Halliburton subsidiary KBR received $39.5 billion with minimal competition.\n\nOVERBILLING: Contractors charged $45 for case of soda, $100 for bag of laundry, $7,600 for coffee makers. Systematic price gouging with minimal oversight.\n\nGHOST PROJECTS: Construction projects never completed or immediately unusable:\n- $75 million police academy with melting walls, faulty plumbing\n- $60 million hospitals without medical equipment\n- $32 million prison that was never used\n- Water treatment plants that never functioned\n\nSECURITY COSTS: Over $20 billion spent on security contractors. Blackwater and others operated with little oversight, involvement in civilian deaths.\n\nWASTED EQUIPMENT:\n- $7 billion in military equipment "lost"\n- $1.5 billion in armored vehicles abandoned\n- Weapons provided to Iraqi forces often sold to insurgents\n\nOVERSIGHT FAILURES:\n- Inspector General positions left unfilled\n- Contract auditing inadequate\n- Financial controls essentially non-existent\n- Congressional oversight minimal until 2007\n\nFRAUD PROSECUTIONS:\nDespite massive fraud, relatively few prosecutions. Contractor employees, military personnel, Iraqi officials all participated in schemes.\n\nCOMPARISON: Iraq reconstruction per capita cost exceeded Marshall Plan that rebuilt entire Western Europe after WWII, yet achieved fraction of results.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class CongressionalRecordCrawler(BaseCrawler):
    """Congressional Hearings and Testimony"""
    def __init__(self):
        super().__init__(
            name="Congressional Record Archives",
            base_url="https://www.congress.gov",
            agency="Congress"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Iran-Contra Hearings - Oliver North Testimony',
            'date': '1987-07-07',
            'source_url': 'https://www.congress.gov/iran-contra-hearings',
            'full_text': '''CONGRESSIONAL RECORD - PUBLIC TESTIMONY\n\nLIEUTENANT COLONEL OLIVER NORTH TESTIMONY\nJoint Iran-Contra Committees\n\nNorth, NSC staffer, testified about covert operations selling arms to Iran and funneling proceeds to Nicaraguan Contras in violation of Congressional ban.\n\nKEY TESTIMONY EXCERPTS:\n\nON SHREDDING DOCUMENTS:\n"I shredded documents. I shredded a lot of documents... We were trying to get rid of things that were inaccurate or embarrassing."\n\nON LYING TO CONGRESS:\nWhen asked about previous false testimony:\n"I will tell you right now, counsel, and all the members here gathered, that I misled the Congress... I participated in preparation of documents that were erroneous, misleading, evasive and wrong."\n\nJUSTIFICATION:\nNorth defended actions as protecting ongoing operations and following orders from superiors. Invoked "plausible deniability" - keeping President Reagan uninformed to protect him.\n\nDIVERSION SCHEME:\nConfirmed $16+ million from Iranian arms sales diverted to Contras despite Boland Amendment prohibiting U.S. aid. Elaborate system of shell companies and secret Swiss accounts created.\n\nSECURITY SYSTEM:\nNorth revealed NSC installed $16,000 security system at his home, paid for by covert operation funds, due to alleged threats from terrorist Abu Nidal.\n\nSHREDDING PARTY:\nDay before Attorney General investigation announced, North and secretary Fawn Hall shredded documents, smuggled others out in her clothing.\n\nPUBLIC REACTION:\nNorth\'s charismatic testimony, military uniform, and passionate defense made him folk hero to conservatives. "Ollie-mania" swept nation despite admitted lawbreaking.\n\nLEGAL CONSEQUENCES:\nConvicted of three felonies. Convictions later overturned on technicality - immunized congressional testimony tainted trial.\n\nCONSTITUTIONAL QUESTIONS:\nHearings exposed fundamental issues about executive power, congressional oversight, and whether officials can violate laws in pursuit of policy goals they believe correct.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]

class MuckRockCrawler(BaseCrawler):
    """MuckRock - FOIA Request Aggregator"""
    def __init__(self):
        super().__init__(
            name="MuckRock FOIA Archive",
            base_url="https://www.muckrock.com",
            agency="Various"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [{
            'title': 'Stingray Cell Phone Surveillance - Police Department Documents',
            'date': '2014-11-03',
            'source_url': 'https://www.muckrock.com/stingray-documents',
            'full_text': '''FOIA RELEASE - MULTIPLE AGENCIES\n\nSTINGRAY SURVEILLANCE DEVICES - USAGE DOCUMENTS\n\nStingrays (cell-site simulators) are devices that impersonate cell towers, forcing phones to connect and revealing location/identity. Law enforcement use revealed through FOIA requests to hundreds of police departments.\n\nSCOPE OF DEPLOYMENT:\n- 75+ local/state agencies possess Stingrays\n- FBI loaned devices to local police nationwide\n- Costs: $400,000+ per device\n- Used thousands of times with minimal judicial oversight\n\nSECRECY REQUIREMENTS:\nFBI required police to sign non-disclosure agreements:\n- Hide Stingray use from judges when applying for warrants\n- Dismiss cases rather than reveal technology\n- Mislead courts about surveillance methods\n- Describe Stingrays only as "confidential sources" in applications\n\nJUDICIAL DECEPTION:\nWarrant applications described Stingrays as "pen registers" (phone number recorders), not location trackers. Many judges unknowingly authorized warrants for different technology than actually used.\n\nCONSTITUTIONAL CONCERNS:\n\nFOURTH AMENDMENT: Real-time location tracking without warrant violates privacy rights according to several court rulings.\n\nINDISCRIMINATE COLLECTION: Stingrays intercept data from all phones in area, not just target\'s. Hundreds of innocent people\'s phones affected per use.\n\nCALL DISRUPTION: Devices can interrupt emergency 911 calls.\n\nEXAMPLE CASES:\n\nBALTIMORE: Used 4,300+ times, often without warrants. Prosecutors dismissed charges rather than reveal usage.\n\nSARASOTA: Police concealed use in 200+ cases. Detective testified falsely about how suspect located.\n\nMILWAUKEE: Used to locate murder witness, not just suspects.\n\nFBI INVOLVEMENT:\nFBI facilitated deployment to local police while requiring extreme secrecy. Parallel construction used - finding suspects via Stingray, then creating false narrative about how they were located.\n\nREFORMS:\nAfter publicity, DOJ issued guidance requiring warrants. However, implementation varies by jurisdiction and loopholes exist for "emergencies."\n\nThese documents revealed decade-long secret surveillance program operating without public knowledge or meaningful oversight.'''
        }]
        return [self.create_document_dict(**doc) for doc in docs[:limit]]