#!/usr/bin/env python3

import requests
import sys
import json
from datetime import datetime
from typing import Dict, Any, List

class IntelligencePlatformTester:
    """Comprehensive test suite for the Declassified Intelligence Platform API"""
    
    def __init__(self, base_url: str = "https://declassified-feed-21.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.session = requests.Session()
        self.tests_run = 0
        self.tests_passed = 0
        self.failed_tests = []
        self.user_id = f"test_user_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        print(f"🔧 Testing Intelligence Platform at: {self.api_url}")
        print(f"👤 Using test user ID: {self.user_id}")
    
    def log_test(self, name: str, success: bool, details: str = "", expected_status: int = None, actual_status: int = None):
        """Log test results"""
        self.tests_run += 1
        if success:
            self.tests_passed += 1
            print(f"✅ {name} - PASSED")
            if details:
                print(f"   {details}")
        else:
            self.failed_tests.append({"name": name, "details": details, "expected_status": expected_status, "actual_status": actual_status})
            status_msg = f" (Expected: {expected_status}, Got: {actual_status})" if expected_status and actual_status else ""
            print(f"❌ {name} - FAILED{status_msg}")
            if details:
                print(f"   {details}")
    
    def api_request(self, method: str, endpoint: str, data: Dict = None, params: Dict = None, expected_status: int = 200) -> tuple:
        """Make API request and return (success, response_data, status_code)"""
        url = f"{self.api_url}{endpoint}"
        try:
            if method.upper() == 'GET':
                response = self.session.get(url, params=params, timeout=30)
            elif method.upper() == 'POST':
                response = self.session.post(url, json=data, params=params, timeout=30)
            elif method.upper() == 'DELETE':
                response = self.session.delete(url, params=params, timeout=30)
            else:
                return False, {}, 0
            
            success = response.status_code == expected_status
            try:
                response_data = response.json()
            except:
                response_data = {}
            
            return success, response_data, response.status_code
        except Exception as e:
            print(f"   Request failed: {str(e)}")
            return False, {}, 0

    def test_api_root(self):
        """Test API root endpoint"""
        success, data, status = self.api_request('GET', '/', expected_status=200)
        self.log_test("API Root", success, f"Response: {data.get('message', '')}", 200, status)
        return success

    def test_get_documents(self):
        """Test document retrieval with pagination"""
        # Test basic document retrieval
        success, data, status = self.api_request('GET', '/documents', expected_status=200)
        documents_count = len(data) if isinstance(data, list) else 0
        self.log_test("Get Documents", success, f"Retrieved {documents_count} documents", 200, status)
        
        if success and documents_count > 0:
            # Test pagination
            success_page, data_page, status_page = self.api_request('GET', '/documents', params={'skip': 5, 'limit': 3}, expected_status=200)
            paginated_count = len(data_page) if isinstance(data_page, list) else 0
            self.log_test("Documents Pagination", success_page, f"Retrieved {paginated_count} documents with pagination", 200, status_page)
            
            # Return first document for further tests
            return data[0] if data else None
        return None

    def test_document_filtering(self):
        """Test document filtering by agency, tag, search"""
        # Test agency filter
        success, data, status = self.api_request('GET', '/documents', params={'agency': 'CIA'}, expected_status=200)
        agency_count = len(data) if isinstance(data, list) else 0
        self.log_test("Filter by Agency", success, f"Retrieved {agency_count} CIA documents", 200, status)
        
        # Test search functionality
        success, data, status = self.api_request('GET', '/documents', params={'search': 'classified'}, expected_status=200)
        search_count = len(data) if isinstance(data, list) else 0
        self.log_test("Search Documents", success, f"Found {search_count} documents matching 'classified'", 200, status)

    def test_single_document(self, document_id: str):
        """Test single document retrieval"""
        if not document_id:
            return False
        
        success, data, status = self.api_request('GET', f'/documents/{document_id}', expected_status=200)
        has_required_fields = all(field in data for field in ['id', 'title', 'agency', 'summary']) if success else False
        self.log_test("Get Single Document", success and has_required_fields, 
                     f"Document '{data.get('title', '')[:50]}...' retrieved" if success else "Failed to get document", 200, status)
        return success

    def test_reactions(self, document_id: str):
        """Test document reaction system"""
        if not document_id:
            return False
        
        reaction_types = ['explosive', 'insightful', 'disturbing', 'suspicious', 'historic']
        all_reactions_success = True
        
        for reaction_type in reaction_types:
            reaction_data = {
                'document_id': document_id,
                'reaction_type': reaction_type,
                'user_id': self.user_id
            }
            
            success, data, status = self.api_request('POST', '/reactions', data=reaction_data, expected_status=200)
            if success:
                print(f"   ✓ {reaction_type} reaction added")
            else:
                print(f"   ✗ {reaction_type} reaction failed")
                all_reactions_success = False
        
        self.log_test("Document Reactions", all_reactions_success, 
                     f"Added reactions for {len(reaction_types)} types" if all_reactions_success else "Some reactions failed", 200, status if 'status' in locals() else None)
        return all_reactions_success

    def test_comments(self, document_id: str):
        """Test comment system"""
        if not document_id:
            return False
        
        # Create a comment
        comment_data = {
            'document_id': document_id,
            'user_name': 'Test Intelligence Analyst',
            'content': 'This document reveals significant intelligence about government operations. The methodology appears sound and the sources are credible.'
        }
        
        success, comment_response, status = self.api_request('POST', '/comments', data=comment_data, expected_status=200)
        self.log_test("Create Comment", success, f"Comment created: '{comment_data['content'][:50]}...'" if success else "Failed to create comment", 200, status)
        
        if success:
            # Retrieve comments for document
            success, comments_data, status = self.api_request('GET', f'/comments/{document_id}', expected_status=200)
            comments_count = len(comments_data) if isinstance(comments_data, list) else 0
            self.log_test("Get Comments", success, f"Retrieved {comments_count} comments for document", 200, status)
            return True
        
        return False

    def test_trending_documents(self):
        """Test trending documents endpoint"""
        success, data, status = self.api_request('GET', '/trending', expected_status=200)
        trending_count = len(data) if isinstance(data, list) else 0
        self.log_test("Get Trending Documents", success, f"Retrieved {trending_count} trending documents", 200, status)
        return success

    def test_tags_and_agencies(self):
        """Test tags and agencies endpoints"""
        # Test tags
        success, tags_data, status = self.api_request('GET', '/tags', expected_status=200)
        tags_count = len(tags_data) if isinstance(tags_data, list) else 0
        self.log_test("Get Tags", success, f"Retrieved {tags_count} tags", 200, status)
        
        # Test agencies
        success, agencies_data, status = self.api_request('GET', '/agencies', expected_status=200)
        agencies_count = len(agencies_data) if isinstance(agencies_data, list) else 0
        self.log_test("Get Agencies", success, f"Retrieved {agencies_count} agencies", 200, status)

    def test_crawler_endpoints(self):
        """Test crawler control endpoints"""
        # Test crawler status
        success, status_data, status = self.api_request('GET', '/crawl/status', expected_status=200)
        unanalyzed_count = status_data.get('unanalyzed_documents', 0) if success else 0
        self.log_test("Crawler Status", success, f"{unanalyzed_count} unanalyzed documents", 200, status)
        
        # Test crawler stats
        success, stats_data, status = self.api_request('GET', '/crawl/stats', expected_status=200)
        total_docs = stats_data.get('total_documents', 0) if success else 0
        self.log_test("Crawler Stats", success, f"Total documents: {total_docs}", 200, status)
        
        # Test manual crawl trigger (don't wait for completion)
        success, trigger_data, status = self.api_request('POST', '/crawl/trigger', params={'documents_per_source': 2}, expected_status=200)
        message = trigger_data.get('message', '') if success else ''
        self.log_test("Trigger Manual Crawl", success, f"Crawl initiated: {message}", 200, status)

    def test_notifications(self):
        """Test notifications endpoint"""
        success, data, status = self.api_request('GET', '/notifications', params={'limit': 10}, expected_status=200)
        notifications_count = len(data) if isinstance(data, list) else 0
        self.log_test("Get Notifications", success, f"Retrieved {notifications_count} notifications", 200, status)

    def test_user_subscriptions(self):
        """Test user subscription system"""
        # Create a subscription
        subscription_data = {
            'email': 'test.analyst@intelligence.gov',
            'name': 'Test Intelligence Analyst',
            'subscription_type': 'agency',
            'value': 'CIA',
            'notification_method': 'email'
        }
        
        success, sub_response, status = self.api_request('POST', '/users/subscribe', params=subscription_data, expected_status=200)
        self.log_test("Create Subscription", success, f"Subscription created for CIA documents" if success else "Failed to create subscription", 200, status)
        
        if success:
            # Get user subscriptions
            email = subscription_data['email']
            success, subs_data, status = self.api_request('GET', f'/users/{email}/subscriptions', expected_status=200)
            subs_count = len(subs_data) if isinstance(subs_data, list) else 0
            self.log_test("Get User Subscriptions", success, f"Retrieved {subs_count} subscriptions for user", 200, status)

    def test_document_ai_analysis(self):
        """Test AI document analysis endpoint"""
        analysis_data = {
            'title': 'Test Classified Document Analysis',
            'full_text': 'This is a test document containing sensitive intelligence information about government operations. The document reveals classified details about security protocols and operational procedures that were previously undisclosed.',
            'agency': 'NSA',
            'date': '2024-01-15'
        }
        
        # Note: This might take longer due to AI processing
        print("   🧠 Testing AI analysis (this may take 10-30 seconds)...")
        success, analysis_response, status = self.api_request('POST', '/documents/analyze', data=analysis_data, expected_status=200)
        
        if success and 'summary' in analysis_response:
            summary_preview = analysis_response['summary'][:100] + '...' if len(analysis_response['summary']) > 100 else analysis_response['summary']
            self.log_test("AI Document Analysis", success, f"Analysis completed: {summary_preview}", 200, status)
        else:
            self.log_test("AI Document Analysis", success, "AI analysis failed or incomplete", 200, status)

    def run_comprehensive_tests(self):
        """Run all API tests"""
        print("\n" + "="*80)
        print("🔍 DECLASSIFIED INTELLIGENCE PLATFORM - COMPREHENSIVE API TESTING")
        print("="*80)
        
        # Basic API tests
        print(f"\n📡 TESTING BASIC API ENDPOINTS")
        print("-" * 50)
        self.test_api_root()
        
        # Document tests
        print(f"\n📄 TESTING DOCUMENT OPERATIONS")
        print("-" * 50)
        sample_document = self.test_get_documents()
        self.test_document_filtering()
        
        if sample_document and 'id' in sample_document:
            document_id = sample_document['id']
            print(f"\n🔍 TESTING SINGLE DOCUMENT: {document_id}")
            print("-" * 50)
            self.test_single_document(document_id)
            
            # Social features
            print(f"\n💬 TESTING SOCIAL FEATURES")
            print("-" * 50)
            self.test_reactions(document_id)
            self.test_comments(document_id)
        
        # Discovery and search
        print(f"\n🔎 TESTING DISCOVERY FEATURES")
        print("-" * 50)
        self.test_trending_documents()
        self.test_tags_and_agencies()
        
        # Crawler system
        print(f"\n🤖 TESTING CRAWLER SYSTEM")
        print("-" * 50)
        self.test_crawler_endpoints()
        
        # Notifications and subscriptions
        print(f"\n🔔 TESTING NOTIFICATIONS & SUBSCRIPTIONS")
        print("-" * 50)
        self.test_notifications()
        self.test_user_subscriptions()
        
        # AI Analysis (may be slow)
        print(f"\n🧠 TESTING AI INTEGRATION")
        print("-" * 50)
        self.test_document_ai_analysis()
        
        # Final results
        self.print_results()

    def print_results(self):
        """Print final test results"""
        print("\n" + "="*80)
        print("📊 FINAL TEST RESULTS")
        print("="*80)
        
        success_rate = (self.tests_passed / self.tests_run * 100) if self.tests_run > 0 else 0
        
        print(f"✅ Tests Passed: {self.tests_passed}")
        print(f"❌ Tests Failed: {len(self.failed_tests)}")
        print(f"📈 Total Tests: {self.tests_run}")
        print(f"📊 Success Rate: {success_rate:.1f}%")
        
        if self.failed_tests:
            print(f"\n❌ FAILED TESTS:")
            print("-" * 50)
            for i, test in enumerate(self.failed_tests, 1):
                print(f"{i}. {test['name']}")
                if test['details']:
                    print(f"   Details: {test['details']}")
                if test['expected_status'] and test['actual_status']:
                    print(f"   Status: Expected {test['expected_status']}, Got {test['actual_status']}")
        
        print(f"\n🏁 Backend API Testing Complete")
        return self.tests_passed == self.tests_run

def main():
    """Main test execution"""
    tester = IntelligencePlatformTester()
    
    try:
        success = tester.run_comprehensive_tests()
        return 0 if success else 1
    except KeyboardInterrupt:
        print("\n\n⚠️  Testing interrupted by user")
        return 1
    except Exception as e:
        print(f"\n\n💥 Critical testing error: {str(e)}")
        return 1

if __name__ == "__main__":
    sys.exit(main())