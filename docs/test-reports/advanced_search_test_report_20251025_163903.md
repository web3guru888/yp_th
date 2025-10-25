# Advanced Search Endpoint Testing Report

**Test Date**: 2025-10-25 16:39:03
**API URL**: http://localhost:8888
**Upstream**: https://www.yellowpages.co.th
**Total Tests**: 11
**Passed**: 11 (100.0%)
**Failed**: 0 (0.0%)

## Summary

✅ **ALL ADVANCED TESTS PASSED**

## Test Results

### ✓ Business Search - Basic

- **Endpoint**: `/search/business`
- **Status**: ✓ PASSED
- **Duration**: 13.73ms
- **HTTP Status**: 200
- **Details**:
  - wrapper_response: `{'message': 'This endpoint returns HTML. Use the URL below to access the search page.', 'url': 'https://www.yellowpages.co.th/en/ypsearch', 'params': {'q': 'restaurant', 'w': 'bangkok'}, 'full_url': 'https://www.yellowpages.co.th/en/ypsearch?q=restaurant&w=bangkok'}`
  - has_url: `True`
  - has_params: `True`
  - query_param: `restaurant`
  - location_param: `bangkok`

### ✓ Business Search - Upstream HTML

- **Endpoint**: `Upstream /en/ypsearch`
- **Status**: ✓ PASSED
- **Duration**: 875.59ms
- **HTTP Status**: 200
- **Details**:
  - content_type: `text/html; charset=UTF-8`
  - response_size: `152969`
  - has_results_indicator: `True`
  - has_branding: `True`
  - charset: `True`

### ✓ Business Search - Thai Language

- **Endpoint**: `/search/business (TH)`
- **Status**: ✓ PASSED
- **Duration**: 3.61ms
- **HTTP Status**: 200
- **Details**:
  - thai_query_encoded: `True`
  - language_path: `True`
  - url_length: `63`

### ✓ Business Search - Edge Cases

- **Endpoint**: `/search/business (special chars)`
- **Status**: ✓ PASSED
- **Duration**: 2.74ms
- **HTTP Status**: 200
- **Details**:
  - special_chars_handled: `True`
  - empty_location_handled: `True`
  - url_encoded_properly: `False`

### ✓ Catalog Search - Basic

- **Endpoint**: `/search/catalog`
- **Status**: ✓ PASSED
- **Duration**: 2.39ms
- **HTTP Status**: 200
- **Details**:
  - has_catalog_param: `True`
  - catalog_value: `laptop`
  - message_provided: `True`

### ✓ Catalog Search - Upstream HTML

- **Endpoint**: `Upstream /en/ypsearch?qc=`
- **Status**: ✓ PASSED
- **Duration**: 725.57ms
- **HTTP Status**: 200
- **Details**:
  - content_type: `text/html; charset=UTF-8`
  - response_size: `474055`
  - catalog_indicators: `True`

### ✓ Catalog Search - Multiple Categories

- **Endpoint**: `/search/catalog (categories)`
- **Status**: ✓ PASSED
- **Duration**: 8.01ms
- **HTTP Status**: 200
- **Details**:
  - categories_tested: `3`
  - all_successful: `True`
  - results: `[{'category': 'electronics', 'status': 200, 'has_url': True}, {'category': 'furniture', 'status': 200, 'has_url': True}, {'category': 'clothing', 'status': 200, 'has_url': True}]`

### ✓ Map Search - Basic

- **Endpoint**: `/search/map`
- **Status**: ✓ PASSED
- **Duration**: 2.57ms
- **HTTP Status**: 200
- **Details**:
  - has_map_param: `True`
  - map_value: `hospital`
  - location: `phuket`

### ✓ Map Search - Upstream HTML

- **Endpoint**: `Upstream /en/ypsearch?qm=`
- **Status**: ✓ PASSED
- **Duration**: 563.96ms
- **HTTP Status**: 200
- **Details**:
  - content_type: `text/html; charset=UTF-8`
  - response_size: `92611`
  - has_map_elements: `True`

### ✓ Map Search - Multiple Locations

- **Endpoint**: `/search/map (locations)`
- **Status**: ✓ PASSED
- **Duration**: 11.89ms
- **HTTP Status**: 200
- **Details**:
  - locations_tested: `4`
  - all_successful: `True`
  - results: `[{'location': 'bangkok', 'language': 'en', 'status': 200, 'has_url': True}, {'location': 'phuket', 'language': 'en', 'status': 200, 'has_url': True}, {'location': 'กรุงเทพ', 'language': 'th', 'status': 200, 'has_url': True}, {'location': 'เชียงใหม่', 'language': 'th', 'status': 200, 'has_url': True}]`

### ✓ Search Consistency

- **Endpoint**: `All search types`
- **Status**: ✓ PASSED
- **Duration**: 7.63ms
- **HTTP Status**: 200
- **Details**:
  - all_endpoints_working: `True`
  - consistent_structure: `True`
  - business_url_valid: `True`
  - catalog_url_valid: `True`
  - map_url_valid: `True`


---

*Generated on 2025-10-25 16:39:03*
