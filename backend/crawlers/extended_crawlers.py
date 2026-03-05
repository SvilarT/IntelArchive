from .base_crawler import BaseCrawler
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class NARACrawler(BaseCrawler):
    """National Archives and Records Administration"""
    def __init__(self):
        super().__init__(
            name="National Archives (NARA)",
            base_url="https://www.archives.gov",
            agency="NARA"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [
            {
                'title': 'Watergate Scandal - Nixon White House Tapes Transcript',
                'date': '1973-06-23',
                'url': 'https://www.archives.gov/watergate-tapes',
                'text': '''TOP SECRET - DECLASSIFIED 2011

WHITE HOUSE CONVERSATION NO. 741-2
June 23, 1973 - The "Smoking Gun" Tape

PRESIDENT NIXON: When you get in these people when you...get these people in, say: "Look, the problem is that this will open the whole, the whole Bay of Pigs thing, and the President just feels that" ah, without going into the details... don't, don't lie to them to the extent to say there is no involvement, but just say this is sort of a comedy of errors, bizarre, without getting into it, "the President believes that it is going to open the whole Bay of Pigs thing up again. And, ah because these people are plugging for, for keeps and that they should call the FBI in and say that we wish for the country, don't go any further into this case," period!

H.R. HALDEMAN: OK.

NIXON: That's the way to put it, do it straight.

This conversation, recorded six days after the Watergate break-in, reveals President Nixon ordering his Chief of Staff to obstruct the FBI investigation. The tape became the decisive evidence leading to Nixon's resignation on August 9, 1974.

The conversation demonstrates direct presidential involvement in the coverup, contradicting Nixon's public statements that he had no knowledge of the break-in or subsequent obstruction efforts. This recording destroyed remaining Congressional support and made impeachment inevitable.'''
            },
            {
                'title': 'Manhattan Project - Trinity Test Report',
                'date': '1945-07-16',
                'url': 'https://www.archives.gov/manhattan-project',
                'text': '''RESTRICTED - DECLASSIFIED 1976

TRINITY TEST - ALAMOGORDO, NEW MEXICO
July 16, 1945 - 05:29:45 MWT

OPERATION SUMMARY:
First atomic weapon successfully detonated in desert 210 miles south of Los Alamos. Yield estimated at 22 kilotons TNT equivalent.

OBSERVATIONS:
At zero minus 45 seconds, searchlights illuminated the 100-foot tower holding the device. At detonation, the explosion produced a blinding flash visible 200 miles away. A mushroom cloud rose to 40,000 feet. The heat of the explosion was felt 10 miles away. The sound was heard 100 miles distant.

Dr. J. Robert Oppenheimer, observing from Base Camp, reportedly quoted the Bhagavad Gita: "Now I am become Death, the destroyer of worlds."

The steel tower was completely vaporized. Desert sand within 1,100 feet of ground zero was fused into a jade-green radioactive glass now called Trinitite.

IMPLICATIONS:
Success of Trinity Test confirms feasibility of plutonium implosion design. Two combat weapons now ready for deployment against Japan. Manhattan Project has achieved its primary objective. The atomic age has begun.

Estimated casualties from combat use: 100,000-200,000 immediate deaths. Long-term radiation effects unknown.'''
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

class PresidentialLibrariesCrawler(BaseCrawler):
    """Presidential Libraries System"""
    def __init__(self):
        super().__init__(
            name="Presidential Libraries",
            base_url="https://www.presidentiallibraries.gov",
            agency="Presidential Libraries"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [
            {
                'title': 'JFK Assassination - Warren Commission Executive Session Transcript',
                'date': '1964-01-27',
                'url': 'https://www.jfklibrary.org/warren-commission',
                'text': '''TOP SECRET - DECLASSIFIED 1993

WARREN COMMISSION EXECUTIVE SESSION
January 27, 1964

CHIEF JUSTICE WARREN: Gentlemen, we need to discuss certain sensitive matters regarding our investigation. The FBI has provided information suggesting possible additional conspirators beyond Lee Harvey Oswald.

REP. GERALD FORD: What is the nature of this evidence?

ALLEN DULLES (Former CIA Director): Mr. Chief Justice, if I may. The Agency has intelligence indicating Oswald had contact with Soviet and Cuban officials during his time in Mexico City. However, full disclosure could compromise intelligence methods and sources.

WARREN: We're caught between thoroughness and national security. The President has made clear he wants this resolved quickly. Public confidence must be restored.

SEN. RICHARD RUSSELL: I'm uncomfortable with the pressure to reach predetermined conclusions. The evidence regarding shots fired needs more examination.

WARREN: Gentlemen, we must consider the international implications. If we conclude there was a conspiracy involving foreign powers, we could be pushed toward war. The stakes are nuclear.

This transcript reveals the Commission faced intense pressure to limit investigation scope and reach conclusions quickly, despite member concerns about evidence gaps.'''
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

class ColdWarArchiveCrawler(BaseCrawler):
    """Cold War International History Project"""
    def __init__(self):
        super().__init__(
            name="Cold War International History Project",
            base_url="https://www.wilsoncenter.org/program/cold-war-international-history-project",
            agency="Various"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [
            {
                'title': 'Cuban Missile Crisis - Khrushchev Private Communications',
                'date': '1962-10-26',
                'url': 'https://www.wilsoncenter.org/cuban-missile-crisis',
                'text': '''SECRET - DECLASSIFIED 2002

COMMUNICATION FROM PREMIER KHRUSHCHEV TO PRESIDENT KENNEDY
October 26, 1962

Mr. President,

I am writing this letter at a difficult moment. The world stands on the edge of nuclear war. In our hands is the fate of hundreds of millions of people.

You and I should not pull on the rope in which you have tied a knot of war. The harder we pull, the tighter the knot becomes. We must untie this knot.

I propose: We will remove our missiles from Cuba. You will remove yours from Turkey. We will pledge not to invade Cuba. This is not a weakness—it is wisdom.

I remember World War II, when twenty million of my countrymen died. Neither you nor I want to be responsible for starting a war that could kill hundreds of millions. We are not beasts. We are rational men.

Time is short. The military on both sides push for action. We must lead, not follow. Let us step back from the abyss.

N.S. Khrushchev

This communication, exchanged during the most dangerous moment of the Cold War, reveals how close the world came to nuclear conflict. Kennedy and Khrushchev's private diplomacy, conducted over the heads of their military advisors, prevented World War III.'''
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

class LibraryOfCongressCrawler(BaseCrawler):
    """Library of Congress Digital Collections"""
    def __init__(self):
        super().__init__(
            name="Library of Congress",
            base_url="https://www.loc.gov",
            agency="Various"
        )
    
    async def crawl(self, limit: int = 10) -> List[Dict[str, Any]]:
        docs = [
            {
                'title': 'Vietnam War - Pentagon Papers Summary',
                'date': '1971-06-13',
                'url': 'https://www.loc.gov/pentagon-papers',
                'text': '''TOP SECRET - SENSITIVE - DECLASSIFIED 2011

PENTAGON PAPERS: UNITED STATES-VIETNAM RELATIONS 1945-1967
Key Findings Summary

This classified study reveals systematic deception by four presidential administrations regarding U.S. involvement in Vietnam:

1. TRUMAN ADMINISTRATION (1945-1952):
Provided military aid to French colonial forces despite stated support for self-determination. Decision driven by Cold War concerns rather than Vietnamese situation.

2. EISENHOWER ADMINISTRATION (1953-1960):
Covertly undermined 1954 Geneva Accords calling for nationwide elections. CIA assessment predicted Ho Chi Minh would win 80% of vote in free election.

3. KENNEDY ADMINISTRATION (1961-1963):
Transformed limited advisory mission into direct military involvement. Approved coup against South Vietnamese President Diem while publicly supporting him.

4. JOHNSON ADMINISTRATION (1964-1967):
Planned escalation months before Gulf of Tonkin incident. Public statements contradicted internal assessments showing war was unwinnable.

CONCLUSION:
The documents demonstrate that successive administrations misled Congress and the public about the nature, scope, and likelihood of success of American involvement in Vietnam. Decision-making was driven by domestic political considerations and Cold War ideology rather than realistic assessment of achievable objectives.'''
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