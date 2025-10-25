# Yellow Pages Thailand - API & Technical Documentation

## Overview

**Website**: https://www.yellowpages.co.th
**Platform**: Drupal 8 CMS
**Server**: nginx/1.19.0
**Purpose**: Business directory and digital marketplace for Thailand

## API Endpoints

### 1. Search & Auto-complete

#### Auto-suggest API
```
GET /api/ypsearch/auto-suggest?q={query}
```

**Parameters**:
- `q` - Search query string

**Response Format**: JSON
```json
{
  "catalog": [
    {
      "label": "dog grooming bkk",
      "value": "dog grooming bkk",
      "heading": "โรงเรียนและโรงแรมสำหรับสัตว์เลี้ยง",
      "image": "/sites/storage/files/styles/50x50/typmedia/olc/80037385/683ff1b9cc494.jpg?itok=1761380231",
      "index": 0,
      "url": "https://www.โรงแรมสุนัข.com/catalog/item/dog-grooming-bkk-EciId3I"
    }
  ]
}
```

**Example**:
```bash
curl "https://www.yellowpages.co.th/api/ypsearch/auto-suggest?q=dog"
```

### 2. Notification API

#### Check Notifications
```
GET /api/notification/check
```

**Response Format**: JSON
```json
{
  "_shopping": [],
  "_shopping_count": 0,
  "_sale": [],
  "_clearSingleCookie": false
}
```

**Example**:
```bash
curl "https://www.yellowpages.co.th/api/notification/check"
```

### 3. Advertisement API

#### Universal Ads
```
GET /api/unvads?category={category}&zone={zone}
```

**Parameters**:
- `category` - Ad category/what parameter
- `zone` - Ad zone identifier

**Response Format**: JSON
```json
{
  "totallist": 0,
  "ads": null
}
```

**Example**:
```bash
curl "https://www.yellowpages.co.th/api/unvads?category=test&zone=1"
```

### 4. RFQ (Request for Quotation) API

#### Delete Document
```
POST /api/rfq/document/delete
```

**Note**: Requires authentication

### 5. Public Endpoints

#### Shop Information
```
GET /public/shopinfo?param={encrypted_param}
```

**Note**: Returns 404 without valid encrypted parameter

#### Banner Information
```
GET /public/banner?param={encrypted_param}
```

**Note**: Returns 404 without valid encrypted parameter

## Frontend Search Endpoints

### Business Search
```
GET /en/ypsearch?q={query}&w={location}
```

**Parameters**:
- `q` - Search query (what)
- `w` - Location (where)

**Example**:
```
https://www.yellowpages.co.th/en/ypsearch?q=dog&w=bangkok
```

### Catalog Search
```
GET /en/ypsearch?qc={query}&w={location}
```

**Parameters**:
- `qc` - Catalog query (what)
- `w` - Location (where)

**Example**:
```
https://www.yellowpages.co.th/en/ypsearch?qc=dog&w=
```

### Map Search
```
GET /en/ypsearch?qm={query}&w={location}
```

**Parameters**:
- `qm` - Map query (what)
- `w` - Location (where)

**Example**:
```
https://www.yellowpages.co.th/en/ypsearch?qm=dog&w=
```

## User Authentication

### Login Endpoint
```
POST /en/user/login
```

**Form Action**: https://www.yellowpages.co.th/en/user/login

## Technical Architecture

### Platform Details

**CMS**: Drupal 8
- Generator: `Drupal 8 (https://www.drupal.org)`
- Custom theme: `yptheme` (located at `/themes/contrib/yptheme/`)
- No public JSON:API, REST API, or GraphQL endpoints enabled
- Custom API implementation

**Server Stack**:
- Web Server: nginx/1.19.0
- Language: PHP (Drupal)
- Frontend: jQuery, Bootstrap, Modernizr

**Security Headers**:
- `content-security-policy: frame-ancestors 'self' *.yellowpages.co.th *.tmcdx.com`
- `cache-control: no-cache, private`
- `cache-control: must-revalidate, no-cache, private`

### Analytics & Tracking

**Google Analytics**:
- Tracking ID: `G-7CJW4GBGL6`
- Implementation: GA4 (Google Analytics 4)

**Google Tag Manager**:
- Container ID: `GTM-WNX644D`

**Custom Tracking**:
- `/track/trackjs.js` - Custom tracking script
- `/track/track.php` - Server-side tracking
- `/track/path-analytic.php` - Path analytics

**Facebook Integration**:
- App ID: `986936604724797`
- Admin ID: `1343761987`

### Mobile Applications

**Android**: https://play.google.com/store/apps/details?id=com.initialive.yellowpages.act
**iOS**: Available on App Store

### Static Assets

**CSS Files** (Aggregated):
- `/sites/storage/files/css/css_*.css`

**JavaScript Files** (Aggregated):
- `/sites/storage/files/js/js_*.js`
- `/core/assets/vendor/modernizr/modernizr.min.js`

**Images**:
- Favicon: `/themes/contrib/yptheme/favicon.ico`
- Logo: `/themes/contrib/yptheme/images/logo/YP_LOGO2018-Y3.png`
- Social Share: `/themes/contrib/yptheme/images/typ-social-share.jpg`

## Drupal Configuration

### JavaScript Settings

The site exposes Drupal settings via `drupalSettings` JavaScript object:

```javascript
drupalSettings = {
  path: {
    baseUrl: "https://www.yellowpages.co.th/",
    currentLanguage: "en" | "th",
    currentPath: "/en/ypsearch"
  }
  // ... additional settings
}
```

### Language Support

**Available Languages**:
- Thai (TH) - Default
- English (EN)

**Language Switching**:
- English: `/en/{path}`
- Thai: `/{path}`

## Robots.txt

```
User-agent: *
Allow: /
```

**Note**: All crawling is allowed

## Known URL Patterns

### Category/Heading Pages
```
/en/heading/{category_name}
```

**Example**:
- `/en/heading/Dog%20Grooming%20Service%20%26%20Supplies`
- `/en/heading/Building%20Designers`

### Other Pages
- `/advertising-consultants` - Advertising consultants information
- `/ads` - Advertise with us
- `/ads/contactus` - Contact for advertising
- `/update-business-info` - Update business information
- `/sourcing` - Find buyers/sellers
- `/greencard/login` - Green Card member login
- `/rfq/confirm` - RFQ confirmation
- `/blog` - Blog section
- `/ebook` - E-book downloads
- `/campaign/promotions` - Promotional campaigns
- `/covid19` - COVID-19 information

## API Limitations

### What's NOT Available

The following standard endpoints are **NOT publicly accessible**:

- `/api` - No general API endpoint
- `/api/docs` - No API documentation
- `/swagger` - No Swagger/OpenAPI specs
- `/graphql` - No GraphQL endpoint
- `/jsonapi` - Drupal JSON:API disabled
- `/rest` - Drupal REST API disabled
- `/entity/node` - Entity endpoints disabled
- `/sitemap.xml` - Sitemap not available

### Database Schema

**No public database schema documentation is available.**

The site does not expose:
- Database structure
- Entity schemas
- API reference documentation
- OpenAPI/Swagger specifications
- GraphQL introspection

## Discovery Methods

Since there is no official API documentation, endpoints can be discovered through:

1. **Browser DevTools**: Monitor network requests in the browser
2. **JavaScript Analysis**: Examine bundled JavaScript files for API calls
3. **Form Inspection**: Analyze form action URLs and AJAX endpoints
4. **Reverse Engineering**: Study the frontend code for API patterns

### JavaScript API References

Found in `/sites/storage/files/js/js_*.js`:

```javascript
// Example API call pattern
let apiUrl = drupalSettings.path.baseUrl + 'api/unvads?category=' + what + '&zone=' + zone;
$.getJSON(apiUrl, function (data) {
    // Handle response
});
```

## Response Formats

All API responses appear to be in **JSON format**.

### Common Response Structure

**Success Response**:
```json
{
  "data": [ ... ],
  "count": 0
}
```

**Error Response**:
```json
{
  "error": "Error message"
}
```

## Authentication

**Cookie-based session management**:
- Cookie: `_cookie_code` (1-year expiration)
- Domain: `.yellowpages.co.th`
- Path: `/`

## Rate Limiting

**Unknown** - No public documentation on rate limits.

## CORS Policy

```
access-control-allow-credentials: true
access-control-allow-origin: https://www.yellowpages.co.th
cross-origin-resource-policy: cross-origin
```

## Notes for Developers

1. **No Official API**: This site does not provide official public API documentation
2. **Reverse Engineering Required**: API endpoints must be discovered through frontend analysis
3. **Authentication**: Many endpoints likely require user authentication
4. **Encrypted Parameters**: Some endpoints use encrypted parameters for security
5. **Language Support**: Most endpoints support both Thai and English via URL path prefix
6. **Custom Implementation**: The API is custom-built, not following standard Drupal REST patterns

## Contact

For official API access or partnership inquiries:
- Website: https://www.yellowpages.co.th/ads/contactus
- Advertising Consultants: https://www.yellowpages.co.th/advertising-consultants

## Last Updated

2025-10-25
