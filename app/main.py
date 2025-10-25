"""
FastAPI wrapper for Yellow Pages Thailand API
"""
import httpx
import logging
from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from typing import Optional
import time

from config import settings
from models import (
    AutoSuggestResponse,
    NotificationResponse,
    AdvertisementResponse,
    ErrorResponse,
    HealthResponse,
    SearchQuery,
    CatalogSearchQuery,
    MapSearchQuery,
)

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Middleware for logging and timing
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()

    # Log request
    logger.info(f"Request: {request.method} {request.url.path}")

    response = await call_next(request)

    # Calculate duration
    duration = time.time() - start_time
    logger.info(f"Response: {response.status_code} - Duration: {duration:.2f}s")

    return response


# Exception handler
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "status_code": exc.status_code,
        },
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": str(exc) if settings.DEBUG else None,
            "status_code": 500,
        },
    )


# Helper function to make requests to upstream
async def make_request(path: str, params: Optional[dict] = None) -> dict:
    """Make HTTP request to Yellow Pages Thailand"""
    url = f"{settings.YELLOWPAGES_BASE_URL}{path}"

    try:
        async with httpx.AsyncClient(timeout=settings.REQUEST_TIMEOUT) as client:
            logger.debug(f"Making request to: {url} with params: {params}")
            response = await client.get(url, params=params)
            response.raise_for_status()
            return response.json()
    except httpx.TimeoutException:
        logger.error(f"Timeout while fetching {url}")
        raise HTTPException(status_code=504, detail="Gateway timeout - upstream service is slow")
    except httpx.HTTPStatusError as e:
        logger.error(f"HTTP error {e.response.status_code} while fetching {url}")
        raise HTTPException(
            status_code=e.response.status_code,
            detail=f"Upstream service error: {e.response.status_code}",
        )
    except Exception as e:
        logger.error(f"Error while fetching {url}: {e}")
        raise HTTPException(status_code=502, detail="Bad gateway - could not reach upstream service")


# Root endpoint
@app.get("/", tags=["General"])
async def root():
    """Root endpoint with API information"""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "description": settings.APP_DESCRIPTION,
        "docs": "/docs",
        "redoc": "/redoc",
        "openapi": "/openapi.json",
    }


# Health check
@app.get("/health", response_model=HealthResponse, tags=["General"])
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        version=settings.APP_VERSION,
        upstream=settings.YELLOWPAGES_BASE_URL,
    )


# Auto-suggest endpoint
@app.get(
    "/api/auto-suggest",
    response_model=AutoSuggestResponse,
    tags=["Search"],
    summary="Get search suggestions",
    description="Returns auto-complete suggestions based on the search query",
)
async def auto_suggest(
    q: str = Query(
        ...,
        description="Search query string",
        min_length=1,
        max_length=256,
        example="dog",
    )
):
    """
    Get auto-suggest results for a search query.

    This endpoint wraps the Yellow Pages Thailand auto-suggest API and returns
    catalog suggestions based on the provided query.

    **Example Response:**
    ```json
    {
      "catalog": [
        {
          "label": "dog grooming bkk",
          "value": "dog grooming bkk",
          "heading": "โรงเรียนและโรงแรมสำหรับสัตว์เลี้ยง",
          "image": "/sites/storage/files/styles/50x50/...",
          "index": 0,
          "url": "https://www.โรงแรมสุนัข.com/catalog/item/..."
        }
      ]
    }
    ```
    """
    data = await make_request("/api/ypsearch/auto-suggest", params={"q": q})
    return AutoSuggestResponse(**data)


# Notification check endpoint
@app.get(
    "/api/notifications",
    response_model=NotificationResponse,
    tags=["User"],
    summary="Check user notifications",
    description="Returns shopping cart items, sale notifications, and cookie status",
)
async def check_notifications():
    """
    Check user notifications including shopping cart and sale items.

    **Note:** This endpoint may require authentication on the upstream service.

    **Example Response:**
    ```json
    {
      "shopping": [],
      "shopping_count": 0,
      "sale": [],
      "clear_single_cookie": false
    }
    ```
    """
    data = await make_request("/api/notification/check")
    return NotificationResponse(**data)


# Advertisement endpoint
@app.get(
    "/api/advertisements",
    response_model=AdvertisementResponse,
    tags=["Advertising"],
    summary="Get advertisements",
    description="Returns advertisements based on category and zone",
)
async def get_advertisements(
    category: str = Query(..., description="Advertisement category", example="electronics"),
    zone: str = Query(..., description="Advertisement zone identifier", example="1"),
):
    """
    Get advertisements by category and zone.

    **Example Response:**
    ```json
    {
      "totallist": 5,
      "ads": [
        {
          "id": "123",
          "title": "Advertisement Title",
          "image": "...",
          "url": "..."
        }
      ]
    }
    ```
    """
    data = await make_request("/api/unvads", params={"category": category, "zone": zone})
    return AdvertisementResponse(**data)


# Business search endpoint (returns HTML, documented for reference)
@app.get(
    "/search/business",
    tags=["Search"],
    summary="Search businesses (HTML)",
    description="Search for businesses - returns HTML page from upstream",
    response_class=JSONResponse,
)
async def search_business(
    q: str = Query(..., description="Search query (what to search for)", example="restaurant"),
    w: Optional[str] = Query("", description="Location filter (where to search)", example="bangkok"),
    lang: str = Query("en", description="Language (en or th)", regex="^(en|th)$"),
):
    """
    Search for businesses on Yellow Pages Thailand.

    **Note:** This endpoint returns the full HTML page from the upstream service,
    not structured JSON data. For auto-suggest results, use `/api/auto-suggest` instead.

    **URL Pattern:** `/{lang}/ypsearch?q={query}&w={location}`
    """
    # This returns HTML, so we'll return a redirect URL instead
    url = f"{settings.YELLOWPAGES_BASE_URL}/{lang}/ypsearch"
    return {
        "message": "This endpoint returns HTML. Use the URL below to access the search page.",
        "url": url,
        "params": {"q": q, "w": w},
        "full_url": f"{url}?q={q}&w={w}",
    }


# Catalog search endpoint
@app.get(
    "/search/catalog",
    tags=["Search"],
    summary="Search catalog (HTML)",
    description="Search product catalog - returns HTML page from upstream",
    response_class=JSONResponse,
)
async def search_catalog(
    qc: str = Query(..., description="Catalog search query", example="laptop"),
    w: Optional[str] = Query("", description="Location filter", example=""),
    lang: str = Query("en", description="Language (en or th)", regex="^(en|th)$"),
):
    """
    Search the product catalog on Yellow Pages Thailand.

    **Note:** This endpoint returns HTML. Returns URL information instead.

    **URL Pattern:** `/{lang}/ypsearch?qc={query}&w={location}`
    """
    url = f"{settings.YELLOWPAGES_BASE_URL}/{lang}/ypsearch"
    return {
        "message": "This endpoint returns HTML. Use the URL below to access the catalog search.",
        "url": url,
        "params": {"qc": qc, "w": w},
        "full_url": f"{url}?qc={qc}&w={w}",
    }


# Map search endpoint
@app.get(
    "/search/map",
    tags=["Search"],
    summary="Search on map (HTML)",
    description="Search businesses on map - returns HTML page from upstream",
    response_class=JSONResponse,
)
async def search_map(
    qm: str = Query(..., description="Map search query", example="hotel"),
    w: Optional[str] = Query("", description="Location filter", example="phuket"),
    lang: str = Query("en", description="Language (en or th)", regex="^(en|th)$"),
):
    """
    Search for businesses on the map view.

    **Note:** This endpoint returns HTML. Returns URL information instead.

    **URL Pattern:** `/{lang}/ypsearch?qm={query}&w={location}`
    """
    url = f"{settings.YELLOWPAGES_BASE_URL}/{lang}/ypsearch"
    return {
        "message": "This endpoint returns HTML. Use the URL below to access the map search.",
        "url": url,
        "params": {"qm": qm, "w": w},
        "full_url": f"{url}?qm={qm}&w={w}",
    }


# Run the application
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower(),
    )
