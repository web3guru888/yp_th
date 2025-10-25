"""
Comprehensive test script for Yellow Pages Thailand API Wrapper
Tests all endpoints, features, and error handling
"""
import asyncio
import httpx
import json
import time
from datetime import datetime
from typing import Dict, List, Any
from dataclasses import dataclass, asdict
from enum import Enum


class TestStatus(Enum):
    """Test result status"""
    PASSED = "✓ PASSED"
    FAILED = "✗ FAILED"
    WARNING = "⚠ WARNING"
    SKIPPED = "○ SKIPPED"


@dataclass
class TestResult:
    """Test result data structure"""
    test_name: str
    endpoint: str
    status: TestStatus
    duration_ms: float
    response_code: int = 0
    error_message: str = ""
    details: Dict[str, Any] = None

    def __post_init__(self):
        if self.details is None:
            self.details = {}


class APITester:
    """Comprehensive API testing class"""

    def __init__(self, base_url: str = "http://localhost:8888"):
        self.base_url = base_url
        self.results: List[TestResult] = []
        self.client = None

    async def setup(self):
        """Setup async HTTP client"""
        self.client = httpx.AsyncClient(timeout=30.0)

    async def teardown(self):
        """Cleanup async HTTP client"""
        if self.client:
            await self.client.aclose()

    async def run_test(self, test_name: str, endpoint: str, test_func) -> TestResult:
        """Run a single test and record results"""
        print(f"\n🔍 Testing: {test_name}")
        print(f"   Endpoint: {endpoint}")

        start_time = time.time()
        try:
            result = await test_func()
            duration_ms = (time.time() - start_time) * 1000

            if result["success"]:
                status = TestStatus.PASSED
                print(f"   {status.value} ({duration_ms:.2f}ms)")
            else:
                status = TestStatus.FAILED
                print(f"   {status.value}: {result.get('error', 'Unknown error')}")

            test_result = TestResult(
                test_name=test_name,
                endpoint=endpoint,
                status=status,
                duration_ms=duration_ms,
                response_code=result.get("status_code", 0),
                error_message=result.get("error", ""),
                details=result.get("details", {})
            )

        except Exception as e:
            duration_ms = (time.time() - start_time) * 1000
            print(f"   {TestStatus.FAILED.value}: {str(e)}")

            test_result = TestResult(
                test_name=test_name,
                endpoint=endpoint,
                status=TestStatus.FAILED,
                duration_ms=duration_ms,
                error_message=str(e)
            )

        self.results.append(test_result)
        return test_result

    # ============== General Endpoint Tests ==============

    async def test_root_endpoint(self) -> Dict:
        """Test root endpoint"""
        try:
            response = await self.client.get(f"{self.base_url}/")
            data = response.json()

            success = (
                response.status_code == 200 and
                "name" in data and
                "version" in data and
                "docs" in data
            )

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "response": data,
                    "has_docs_link": "docs" in data,
                    "has_version": "version" in data
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_health_check(self) -> Dict:
        """Test health check endpoint"""
        try:
            response = await self.client.get(f"{self.base_url}/health")
            data = response.json()

            success = (
                response.status_code == 200 and
                data.get("status") == "healthy" and
                "version" in data and
                "upstream" in data
            )

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "status": data.get("status"),
                    "version": data.get("version"),
                    "upstream": data.get("upstream")
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_openapi_schema(self) -> Dict:
        """Test OpenAPI schema endpoint"""
        try:
            response = await self.client.get(f"{self.base_url}/openapi.json")
            data = response.json()

            success = (
                response.status_code == 200 and
                "openapi" in data and
                "paths" in data
            )

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "openapi_version": data.get("openapi"),
                    "total_paths": len(data.get("paths", {})),
                    "has_info": "info" in data
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ============== Search Endpoint Tests ==============

    async def test_auto_suggest_valid(self) -> Dict:
        """Test auto-suggest with valid query"""
        try:
            response = await self.client.get(
                f"{self.base_url}/api/auto-suggest",
                params={"q": "dog"}
            )
            data = response.json()

            success = (
                response.status_code == 200 and
                "catalog" in data and
                isinstance(data["catalog"], list)
            )

            catalog_count = len(data.get("catalog", []))
            has_results = catalog_count > 0

            details = {
                "catalog_count": catalog_count,
                "has_results": has_results
            }

            if has_results:
                first_item = data["catalog"][0]
                details["first_item_keys"] = list(first_item.keys())
                details["has_label"] = "label" in first_item
                details["has_url"] = "url" in first_item
                details["has_image"] = "image" in first_item

            return {
                "success": success,
                "status_code": response.status_code,
                "details": details
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_auto_suggest_empty_query(self) -> Dict:
        """Test auto-suggest with empty query (should fail validation)"""
        try:
            response = await self.client.get(
                f"{self.base_url}/api/auto-suggest",
                params={"q": ""}
            )

            # Should return validation error (422)
            success = response.status_code == 422

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "expected_error": True,
                    "got_validation_error": response.status_code == 422
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_auto_suggest_missing_param(self) -> Dict:
        """Test auto-suggest without required parameter"""
        try:
            response = await self.client.get(f"{self.base_url}/api/auto-suggest")

            # Should return validation error (422)
            success = response.status_code == 422

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "expected_error": True,
                    "got_validation_error": response.status_code == 422
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_auto_suggest_thai_query(self) -> Dict:
        """Test auto-suggest with Thai characters"""
        try:
            response = await self.client.get(
                f"{self.base_url}/api/auto-suggest",
                params={"q": "ร้านอาหาร"}
            )
            data = response.json()

            success = (
                response.status_code == 200 and
                "catalog" in data
            )

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "catalog_count": len(data.get("catalog", [])),
                    "supports_thai": True
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ============== Notification Endpoint Tests ==============

    async def test_notifications(self) -> Dict:
        """Test notifications endpoint"""
        try:
            response = await self.client.get(f"{self.base_url}/api/notifications")
            data = response.json()

            success = response.status_code == 200

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "has_shopping": "shopping" in data or "_shopping" in data,
                    "has_shopping_count": "shopping_count" in data or "_shopping_count" in data,
                    "has_sale": "sale" in data or "_sale" in data,
                    "response_keys": list(data.keys())
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ============== Advertisement Endpoint Tests ==============

    async def test_advertisements_valid(self) -> Dict:
        """Test advertisements endpoint with valid parameters"""
        try:
            response = await self.client.get(
                f"{self.base_url}/api/advertisements",
                params={"category": "test", "zone": "1"}
            )
            data = response.json()

            success = (
                response.status_code == 200 and
                "totallist" in data
            )

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "totallist": data.get("totallist", 0),
                    "has_ads": "ads" in data,
                    "ads_count": len(data.get("ads", [])) if data.get("ads") else 0
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_advertisements_missing_params(self) -> Dict:
        """Test advertisements endpoint without required parameters"""
        try:
            response = await self.client.get(f"{self.base_url}/api/advertisements")

            # Should return validation error (422)
            success = response.status_code == 422

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "expected_error": True,
                    "got_validation_error": response.status_code == 422
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ============== Search URL Endpoint Tests ==============

    async def test_business_search(self) -> Dict:
        """Test business search endpoint"""
        try:
            response = await self.client.get(
                f"{self.base_url}/search/business",
                params={"q": "restaurant", "w": "bangkok", "lang": "en"}
            )
            data = response.json()

            success = (
                response.status_code == 200 and
                "url" in data and
                "full_url" in data
            )

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "has_url": "url" in data,
                    "has_full_url": "full_url" in data,
                    "has_params": "params" in data
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_catalog_search(self) -> Dict:
        """Test catalog search endpoint"""
        try:
            response = await self.client.get(
                f"{self.base_url}/search/catalog",
                params={"qc": "laptop", "lang": "en"}
            )
            data = response.json()

            success = (
                response.status_code == 200 and
                "url" in data
            )

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "has_url": "url" in data,
                    "response_keys": list(data.keys())
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_map_search(self) -> Dict:
        """Test map search endpoint"""
        try:
            response = await self.client.get(
                f"{self.base_url}/search/map",
                params={"qm": "hotel", "w": "phuket", "lang": "th"}
            )
            data = response.json()

            success = (
                response.status_code == 200 and
                "url" in data
            )

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "has_url": "url" in data,
                    "lang_param": "th"
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ============== Error Handling Tests ==============

    async def test_invalid_endpoint(self) -> Dict:
        """Test non-existent endpoint"""
        try:
            response = await self.client.get(f"{self.base_url}/api/nonexistent")

            # Should return 404
            success = response.status_code == 404

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "expected_404": True,
                    "got_404": response.status_code == 404
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_docs_endpoint(self) -> Dict:
        """Test API documentation endpoint"""
        try:
            response = await self.client.get(f"{self.base_url}/docs")

            success = response.status_code == 200

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "docs_available": response.status_code == 200,
                    "content_type": response.headers.get("content-type", "")
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_redoc_endpoint(self) -> Dict:
        """Test ReDoc documentation endpoint"""
        try:
            response = await self.client.get(f"{self.base_url}/redoc")

            success = response.status_code == 200

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "redoc_available": response.status_code == 200
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ============== Performance Tests ==============

    async def test_response_time(self) -> Dict:
        """Test average response time"""
        try:
            times = []
            iterations = 5

            for i in range(iterations):
                start = time.time()
                response = await self.client.get(f"{self.base_url}/health")
                duration = (time.time() - start) * 1000
                times.append(duration)

            avg_time = sum(times) / len(times)
            min_time = min(times)
            max_time = max(times)

            # Success if average response time is under 1 second
            success = avg_time < 1000

            return {
                "success": success,
                "status_code": 200,
                "details": {
                    "avg_response_ms": round(avg_time, 2),
                    "min_response_ms": round(min_time, 2),
                    "max_response_ms": round(max_time, 2),
                    "iterations": iterations
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ============== Main Test Runner ==============

    async def run_all_tests(self):
        """Run all tests"""
        print("=" * 70)
        print("🚀 Yellow Pages Thailand API Wrapper - Comprehensive Test Suite")
        print("=" * 70)
        print(f"Testing API at: {self.base_url}")
        print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 70)

        await self.setup()

        # General endpoint tests
        print("\n" + "=" * 70)
        print("📌 GENERAL ENDPOINT TESTS")
        print("=" * 70)
        await self.run_test("Root Endpoint", "/", self.test_root_endpoint)
        await self.run_test("Health Check", "/health", self.test_health_check)
        await self.run_test("OpenAPI Schema", "/openapi.json", self.test_openapi_schema)
        await self.run_test("API Docs", "/docs", self.test_docs_endpoint)
        await self.run_test("ReDoc", "/redoc", self.test_redoc_endpoint)

        # Search endpoint tests
        print("\n" + "=" * 70)
        print("🔍 SEARCH ENDPOINT TESTS")
        print("=" * 70)
        await self.run_test("Auto-suggest (Valid)", "/api/auto-suggest?q=dog", self.test_auto_suggest_valid)
        await self.run_test("Auto-suggest (Thai)", "/api/auto-suggest?q=ร้านอาหาร", self.test_auto_suggest_thai_query)
        await self.run_test("Auto-suggest (Empty)", "/api/auto-suggest?q=", self.test_auto_suggest_empty_query)
        await self.run_test("Auto-suggest (Missing Param)", "/api/auto-suggest", self.test_auto_suggest_missing_param)
        await self.run_test("Business Search", "/search/business", self.test_business_search)
        await self.run_test("Catalog Search", "/search/catalog", self.test_catalog_search)
        await self.run_test("Map Search", "/search/map", self.test_map_search)

        # User endpoint tests
        print("\n" + "=" * 70)
        print("👤 USER ENDPOINT TESTS")
        print("=" * 70)
        await self.run_test("Notifications", "/api/notifications", self.test_notifications)

        # Advertisement tests
        print("\n" + "=" * 70)
        print("📢 ADVERTISEMENT ENDPOINT TESTS")
        print("=" * 70)
        await self.run_test("Advertisements (Valid)", "/api/advertisements", self.test_advertisements_valid)
        await self.run_test("Advertisements (Missing Params)", "/api/advertisements", self.test_advertisements_missing_params)

        # Error handling tests
        print("\n" + "=" * 70)
        print("⚠️  ERROR HANDLING TESTS")
        print("=" * 70)
        await self.run_test("Invalid Endpoint", "/api/nonexistent", self.test_invalid_endpoint)

        # Performance tests
        print("\n" + "=" * 70)
        print("⚡ PERFORMANCE TESTS")
        print("=" * 70)
        await self.run_test("Response Time", "/health", self.test_response_time)

        await self.teardown()

        # Print summary
        self.print_summary()

    def print_summary(self):
        """Print test summary"""
        print("\n" + "=" * 70)
        print("📊 TEST SUMMARY")
        print("=" * 70)

        total = len(self.results)
        passed = sum(1 for r in self.results if r.status == TestStatus.PASSED)
        failed = sum(1 for r in self.results if r.status == TestStatus.FAILED)
        warnings = sum(1 for r in self.results if r.status == TestStatus.WARNING)

        print(f"Total Tests: {total}")
        print(f"{TestStatus.PASSED.value}: {passed}")
        print(f"{TestStatus.FAILED.value}: {failed}")
        print(f"{TestStatus.WARNING.value}: {warnings}")
        print(f"Success Rate: {(passed/total*100):.1f}%")

        avg_duration = sum(r.duration_ms for r in self.results) / len(self.results)
        print(f"Average Test Duration: {avg_duration:.2f}ms")

        print("\n" + "=" * 70)
        print(f"End Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 70)

    def generate_report(self) -> str:
        """Generate markdown report"""
        total = len(self.results)
        passed = sum(1 for r in self.results if r.status == TestStatus.PASSED)
        failed = sum(1 for r in self.results if r.status == TestStatus.FAILED)
        warnings = sum(1 for r in self.results if r.status == TestStatus.WARNING)

        report = f"""# Yellow Pages Thailand API Wrapper - Test Report

## Test Execution Summary

**Test Date**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**API Base URL**: {self.base_url}
**Total Tests**: {total}
**Passed**: {passed} ({passed/total*100:.1f}%)
**Failed**: {failed} ({failed/total*100:.1f}%)
**Warnings**: {warnings}

## Overall Status

"""
        if failed == 0:
            report += "✅ **ALL TESTS PASSED**\n\n"
        else:
            report += f"⚠️ **{failed} TEST(S) FAILED**\n\n"

        # Summary statistics
        avg_duration = sum(r.duration_ms for r in self.results) / len(self.results)
        report += f"""## Performance Metrics

- **Average Response Time**: {avg_duration:.2f}ms
- **Total Test Duration**: {sum(r.duration_ms for r in self.results):.2f}ms

"""

        # Detailed results by category
        categories = {
            "General Endpoints": [],
            "Search Endpoints": [],
            "User Endpoints": [],
            "Advertisement Endpoints": [],
            "Error Handling": [],
            "Performance": []
        }

        for result in self.results:
            if "Root" in result.test_name or "Health" in result.test_name or "OpenAPI" in result.test_name or "Docs" in result.test_name or "ReDoc" in result.test_name:
                categories["General Endpoints"].append(result)
            elif "Auto-suggest" in result.test_name or "Business Search" in result.test_name or "Catalog" in result.test_name or "Map" in result.test_name:
                categories["Search Endpoints"].append(result)
            elif "Notification" in result.test_name:
                categories["User Endpoints"].append(result)
            elif "Advertisement" in result.test_name:
                categories["Advertisement Endpoints"].append(result)
            elif "Invalid" in result.test_name:
                categories["Error Handling"].append(result)
            elif "Response Time" in result.test_name:
                categories["Performance"].append(result)

        for category, results in categories.items():
            if results:
                report += f"## {category}\n\n"
                report += "| Test Name | Endpoint | Status | Duration (ms) | Status Code |\n"
                report += "|-----------|----------|--------|---------------|-------------|\n"

                for result in results:
                    status_icon = "✓" if result.status == TestStatus.PASSED else "✗"
                    report += f"| {status_icon} {result.test_name} | `{result.endpoint}` | {result.status.value} | {result.duration_ms:.2f} | {result.response_code} |\n"

                report += "\n"

        # Detailed test results
        report += "## Detailed Test Results\n\n"

        for result in self.results:
            report += f"### {result.test_name}\n\n"
            report += f"- **Endpoint**: `{result.endpoint}`\n"
            report += f"- **Status**: {result.status.value}\n"
            report += f"- **Duration**: {result.duration_ms:.2f}ms\n"
            report += f"- **HTTP Status Code**: {result.response_code}\n"

            if result.error_message:
                report += f"- **Error**: {result.error_message}\n"

            if result.details:
                report += f"- **Details**:\n"
                for key, value in result.details.items():
                    report += f"  - {key}: `{value}`\n"

            report += "\n"

        # Recommendations
        report += "## Recommendations\n\n"

        if failed > 0:
            report += "### Failed Tests\n\n"
            for result in self.results:
                if result.status == TestStatus.FAILED:
                    report += f"- **{result.test_name}**: {result.error_message}\n"
            report += "\n"

        report += """### General Recommendations

1. **Server Status**: Ensure the API server is running before executing tests
2. **Network**: Check network connectivity to upstream services
3. **Rate Limiting**: Consider implementing rate limiting for production
4. **Caching**: Add caching layer for frequently accessed endpoints
5. **Monitoring**: Implement health checks and monitoring in production
6. **Documentation**: Keep API documentation up to date with changes

"""

        # Endpoint coverage
        report += "## Endpoint Coverage\n\n"
        report += "The following endpoints were tested:\n\n"
        report += "- ✅ Root endpoint (`/`)\n"
        report += "- ✅ Health check (`/health`)\n"
        report += "- ✅ OpenAPI schema (`/openapi.json`)\n"
        report += "- ✅ API documentation (`/docs`)\n"
        report += "- ✅ ReDoc documentation (`/redoc`)\n"
        report += "- ✅ Auto-suggest (`/api/auto-suggest`)\n"
        report += "- ✅ Notifications (`/api/notifications`)\n"
        report += "- ✅ Advertisements (`/api/advertisements`)\n"
        report += "- ✅ Business search (`/search/business`)\n"
        report += "- ✅ Catalog search (`/search/catalog`)\n"
        report += "- ✅ Map search (`/search/map`)\n"
        report += "- ✅ Error handling (404, 422)\n"
        report += "- ✅ Performance testing\n\n"

        report += "## Conclusion\n\n"

        if failed == 0:
            report += "All tests passed successfully! The API wrapper is functioning as expected.\n"
        else:
            report += f"{failed} test(s) failed. Please review the failed tests and fix the issues.\n"

        report += f"\n---\n\n*Generated by API Test Suite on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n"

        return report


async def main():
    """Main entry point"""
    tester = APITester()
    await tester.run_all_tests()

    # Generate and save report
    report = tester.generate_report()

    report_filename = f"test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    with open(report_filename, "w", encoding="utf-8") as f:
        f.write(report)

    print(f"\n📄 Test report saved to: {report_filename}")

    # Also save JSON results
    json_filename = f"test_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    json_results = [
        {
            "test_name": r.test_name,
            "endpoint": r.endpoint,
            "status": r.status.value,
            "duration_ms": r.duration_ms,
            "response_code": r.response_code,
            "error_message": r.error_message,
            "details": r.details
        }
        for r in tester.results
    ]

    with open(json_filename, "w", encoding="utf-8") as f:
        json.dump(json_results, f, indent=2, ensure_ascii=False)

    print(f"📄 JSON results saved to: {json_filename}")


if __name__ == "__main__":
    asyncio.run(main())
