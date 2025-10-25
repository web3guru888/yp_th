"""
Advanced testing for Business, Catalog, and Map search endpoints
Tests actual HTML responses from Yellow Pages Thailand
"""
import asyncio
import httpx
import json
from datetime import datetime
from typing import Dict, List
from dataclasses import dataclass
from enum import Enum


class TestStatus(Enum):
    """Test result status"""
    PASSED = "✓ PASSED"
    FAILED = "✗ FAILED"
    WARNING = "⚠ WARNING"


@dataclass
class AdvancedTestResult:
    """Advanced test result data structure"""
    test_name: str
    endpoint: str
    status: TestStatus
    duration_ms: float
    response_code: int = 0
    error_message: str = ""
    details: Dict = None

    def __post_init__(self):
        if self.details is None:
            self.details = {}


class SearchTester:
    """Advanced search endpoint tester"""

    def __init__(self, base_url: str = "http://localhost:8888"):
        self.base_url = base_url
        self.upstream_base = "https://www.yellowpages.co.th"
        self.results: List[AdvancedTestResult] = []
        self.client = None

    async def setup(self):
        """Setup async HTTP client"""
        self.client = httpx.AsyncClient(timeout=30.0, follow_redirects=True)

    async def teardown(self):
        """Cleanup async HTTP client"""
        if self.client:
            await self.client.aclose()

    # ============== Business Search Tests ==============

    async def test_business_search_basic(self) -> Dict:
        """Test basic business search"""
        try:
            response = await self.client.get(
                f"{self.base_url}/search/business",
                params={"q": "restaurant", "w": "bangkok", "lang": "en"}
            )
            data = response.json()

            # Verify URL structure
            success = (
                response.status_code == 200 and
                "full_url" in data and
                "yellowpages.co.th" in data["full_url"] and
                "q=restaurant" in data["full_url"]
            )

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "wrapper_response": data,
                    "has_url": "url" in data,
                    "has_params": "params" in data,
                    "query_param": data.get("params", {}).get("q"),
                    "location_param": data.get("params", {}).get("w"),
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_business_search_upstream(self) -> Dict:
        """Test actual upstream business search"""
        try:
            response = await self.client.get(
                f"{self.upstream_base}/en/ypsearch",
                params={"q": "hotel", "w": "bangkok"}
            )

            # Check if we got HTML response
            content_type = response.headers.get("content-type", "")
            html_content = response.text

            success = (
                response.status_code == 200 and
                "text/html" in content_type and
                len(html_content) > 1000
            )

            # Extract some info from HTML
            has_results = "Search Results" in html_content or "ผลการค้นหา" in html_content
            has_yellowpages_branding = "Yellow" in html_content or "yellowpages" in html_content.lower()

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "content_type": content_type,
                    "response_size": len(html_content),
                    "has_results_indicator": has_results,
                    "has_branding": has_yellowpages_branding,
                    "charset": "utf-8" in content_type.lower(),
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_business_search_thai(self) -> Dict:
        """Test business search with Thai language"""
        try:
            response = await self.client.get(
                f"{self.base_url}/search/business",
                params={"q": "ร้านอาหาร", "w": "กรุงเทพ", "lang": "th"}
            )
            data = response.json()

            # Check Thai parameters are properly encoded in URL
            full_url = data.get("full_url", "")

            success = (
                response.status_code == 200 and
                full_url and
                "yellowpages.co.th" in full_url
            )

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "thai_query_encoded": "q=" in full_url,
                    "language_path": "/ypsearch" in full_url or "/th/" in full_url,
                    "url_length": len(full_url),
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_business_search_edge_cases(self) -> Dict:
        """Test business search edge cases"""
        try:
            # Test with special characters
            response = await self.client.get(
                f"{self.base_url}/search/business",
                params={"q": "café & restaurant", "w": "", "lang": "en"}
            )
            data = response.json()

            success = response.status_code == 200 and "full_url" in data

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "special_chars_handled": "full_url" in data,
                    "empty_location_handled": data.get("params", {}).get("w") == "",
                    "url_encoded_properly": "%20" in data.get("full_url", "") or "+" in data.get("full_url", ""),
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ============== Catalog Search Tests ==============

    async def test_catalog_search_basic(self) -> Dict:
        """Test basic catalog search"""
        try:
            response = await self.client.get(
                f"{self.base_url}/search/catalog",
                params={"qc": "laptop", "w": "", "lang": "en"}
            )
            data = response.json()

            success = (
                response.status_code == 200 and
                "full_url" in data and
                "qc=laptop" in data["full_url"]
            )

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "has_catalog_param": "qc" in data.get("params", {}),
                    "catalog_value": data.get("params", {}).get("qc"),
                    "message_provided": "message" in data,
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_catalog_search_upstream(self) -> Dict:
        """Test actual upstream catalog search"""
        try:
            response = await self.client.get(
                f"{self.upstream_base}/en/ypsearch",
                params={"qc": "smartphone", "w": ""}
            )

            content_type = response.headers.get("content-type", "")
            html_content = response.text

            success = (
                response.status_code == 200 and
                "text/html" in content_type
            )

            # Check for catalog-specific indicators
            has_catalog_results = "catalog" in html_content.lower() or "สินค้า" in html_content

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "content_type": content_type,
                    "response_size": len(html_content),
                    "catalog_indicators": has_catalog_results,
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_catalog_search_categories(self) -> Dict:
        """Test catalog search with different product categories"""
        try:
            categories = ["electronics", "furniture", "clothing"]
            results = []

            for category in categories:
                response = await self.client.get(
                    f"{self.base_url}/search/catalog",
                    params={"qc": category, "lang": "en"}
                )
                results.append({
                    "category": category,
                    "status": response.status_code,
                    "has_url": "full_url" in response.json()
                })

            success = all(r["status"] == 200 and r["has_url"] for r in results)

            return {
                "success": success,
                "status_code": 200,
                "details": {
                    "categories_tested": len(categories),
                    "all_successful": success,
                    "results": results,
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ============== Map Search Tests ==============

    async def test_map_search_basic(self) -> Dict:
        """Test basic map search"""
        try:
            response = await self.client.get(
                f"{self.base_url}/search/map",
                params={"qm": "hospital", "w": "phuket", "lang": "en"}
            )
            data = response.json()

            success = (
                response.status_code == 200 and
                "full_url" in data and
                "qm=hospital" in data["full_url"]
            )

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "has_map_param": "qm" in data.get("params", {}),
                    "map_value": data.get("params", {}).get("qm"),
                    "location": data.get("params", {}).get("w"),
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_map_search_upstream(self) -> Dict:
        """Test actual upstream map search"""
        try:
            response = await self.client.get(
                f"{self.upstream_base}/en/ypsearch",
                params={"qm": "cafe", "w": "chiang mai"}
            )

            content_type = response.headers.get("content-type", "")
            html_content = response.text

            success = (
                response.status_code == 200 and
                "text/html" in content_type
            )

            # Check for map-specific indicators
            has_map_indicators = any([
                "map" in html_content.lower(),
                "google.maps" in html_content.lower(),
                "latitude" in html_content.lower(),
                "แผนที่" in html_content
            ])

            return {
                "success": success,
                "status_code": response.status_code,
                "details": {
                    "content_type": content_type,
                    "response_size": len(html_content),
                    "has_map_elements": has_map_indicators,
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def test_map_search_locations(self) -> Dict:
        """Test map search with different locations"""
        try:
            locations = [
                ("bangkok", "en"),
                ("phuket", "en"),
                ("กรุงเทพ", "th"),
                ("เชียงใหม่", "th"),
            ]
            results = []

            for location, lang in locations:
                response = await self.client.get(
                    f"{self.base_url}/search/map",
                    params={"qm": "hotel", "w": location, "lang": lang}
                )
                results.append({
                    "location": location,
                    "language": lang,
                    "status": response.status_code,
                    "has_url": "full_url" in response.json()
                })

            success = all(r["status"] == 200 and r["has_url"] for r in results)

            return {
                "success": success,
                "status_code": 200,
                "details": {
                    "locations_tested": len(locations),
                    "all_successful": success,
                    "results": results,
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ============== Cross-functional Tests ==============

    async def test_search_consistency(self) -> Dict:
        """Test consistency across search types"""
        try:
            query = "coffee shop"
            location = "bangkok"

            # Test all three search types with same query
            business_response = await self.client.get(
                f"{self.base_url}/search/business",
                params={"q": query, "w": location, "lang": "en"}
            )

            catalog_response = await self.client.get(
                f"{self.base_url}/search/catalog",
                params={"qc": query, "w": location, "lang": "en"}
            )

            map_response = await self.client.get(
                f"{self.base_url}/search/map",
                params={"qm": query, "w": location, "lang": "en"}
            )

            all_successful = all([
                business_response.status_code == 200,
                catalog_response.status_code == 200,
                map_response.status_code == 200,
            ])

            # Check response structure consistency
            business_data = business_response.json()
            catalog_data = catalog_response.json()
            map_data = map_response.json()

            consistent_structure = all([
                "url" in business_data and "url" in catalog_data and "url" in map_data,
                "full_url" in business_data and "full_url" in catalog_data and "full_url" in map_data,
            ])

            success = all_successful and consistent_structure

            return {
                "success": success,
                "status_code": 200,
                "details": {
                    "all_endpoints_working": all_successful,
                    "consistent_structure": consistent_structure,
                    "business_url_valid": "yellowpages.co.th" in business_data.get("full_url", ""),
                    "catalog_url_valid": "yellowpages.co.th" in catalog_data.get("full_url", ""),
                    "map_url_valid": "yellowpages.co.th" in map_data.get("full_url", ""),
                }
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ============== Test Runner ==============

    async def run_test(self, test_name: str, endpoint: str, test_func):
        """Run a single test"""
        print(f"\n🔍 Testing: {test_name}")
        print(f"   Endpoint: {endpoint}")

        import time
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

            test_result = AdvancedTestResult(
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

            test_result = AdvancedTestResult(
                test_name=test_name,
                endpoint=endpoint,
                status=TestStatus.FAILED,
                duration_ms=duration_ms,
                error_message=str(e)
            )

        self.results.append(test_result)
        return test_result

    async def run_all_tests(self):
        """Run all advanced search tests"""
        print("=" * 70)
        print("🔎 Advanced Search Endpoint Testing Suite")
        print("=" * 70)
        print(f"Testing API at: {self.base_url}")
        print(f"Upstream: {self.upstream_base}")
        print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 70)

        await self.setup()

        # Business Search Tests
        print("\n" + "=" * 70)
        print("🏢 BUSINESS SEARCH TESTS")
        print("=" * 70)
        await self.run_test("Business Search - Basic", "/search/business", self.test_business_search_basic)
        await self.run_test("Business Search - Upstream HTML", "Upstream /en/ypsearch", self.test_business_search_upstream)
        await self.run_test("Business Search - Thai Language", "/search/business (TH)", self.test_business_search_thai)
        await self.run_test("Business Search - Edge Cases", "/search/business (special chars)", self.test_business_search_edge_cases)

        # Catalog Search Tests
        print("\n" + "=" * 70)
        print("📦 CATALOG SEARCH TESTS")
        print("=" * 70)
        await self.run_test("Catalog Search - Basic", "/search/catalog", self.test_catalog_search_basic)
        await self.run_test("Catalog Search - Upstream HTML", "Upstream /en/ypsearch?qc=", self.test_catalog_search_upstream)
        await self.run_test("Catalog Search - Multiple Categories", "/search/catalog (categories)", self.test_catalog_search_categories)

        # Map Search Tests
        print("\n" + "=" * 70)
        print("🗺️  MAP SEARCH TESTS")
        print("=" * 70)
        await self.run_test("Map Search - Basic", "/search/map", self.test_map_search_basic)
        await self.run_test("Map Search - Upstream HTML", "Upstream /en/ypsearch?qm=", self.test_map_search_upstream)
        await self.run_test("Map Search - Multiple Locations", "/search/map (locations)", self.test_map_search_locations)

        # Cross-functional Tests
        print("\n" + "=" * 70)
        print("🔄 CROSS-FUNCTIONAL TESTS")
        print("=" * 70)
        await self.run_test("Search Consistency", "All search types", self.test_search_consistency)

        await self.teardown()

        # Print summary
        self.print_summary()
        return self.generate_report()

    def print_summary(self):
        """Print test summary"""
        print("\n" + "=" * 70)
        print("📊 TEST SUMMARY")
        print("=" * 70)

        total = len(self.results)
        passed = sum(1 for r in self.results if r.status == TestStatus.PASSED)
        failed = sum(1 for r in self.results if r.status == TestStatus.FAILED)

        print(f"Total Tests: {total}")
        print(f"{TestStatus.PASSED.value}: {passed}")
        print(f"{TestStatus.FAILED.value}: {failed}")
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

        report = f"""# Advanced Search Endpoint Testing Report

**Test Date**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**API URL**: {self.base_url}
**Upstream**: {self.upstream_base}
**Total Tests**: {total}
**Passed**: {passed} ({passed/total*100:.1f}%)
**Failed**: {failed} ({failed/total*100:.1f}%)

## Summary

"""
        if failed == 0:
            report += "✅ **ALL ADVANCED TESTS PASSED**\n\n"
        else:
            report += f"⚠️ **{failed} TEST(S) FAILED**\n\n"

        # Test results by category
        report += "## Test Results\n\n"

        for result in self.results:
            status_icon = "✓" if result.status == TestStatus.PASSED else "✗"
            report += f"### {status_icon} {result.test_name}\n\n"
            report += f"- **Endpoint**: `{result.endpoint}`\n"
            report += f"- **Status**: {result.status.value}\n"
            report += f"- **Duration**: {result.duration_ms:.2f}ms\n"
            report += f"- **HTTP Status**: {result.response_code}\n"

            if result.error_message:
                report += f"- **Error**: {result.error_message}\n"

            if result.details:
                report += f"- **Details**:\n"
                for key, value in result.details.items():
                    report += f"  - {key}: `{value}`\n"

            report += "\n"

        report += f"\n---\n\n*Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n"

        return report


async def main():
    """Main entry point"""
    tester = SearchTester()
    report = await tester.run_all_tests()

    # Save report
    report_filename = f"advanced_search_test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    with open(report_filename, "w", encoding="utf-8") as f:
        f.write(report)

    print(f"\n📄 Advanced test report saved to: {report_filename}")


if __name__ == "__main__":
    asyncio.run(main())
