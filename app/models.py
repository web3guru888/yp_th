"""
Pydantic models for Yellow Pages Thailand API wrapper
"""
from typing import Optional, List
from pydantic import BaseModel, Field


# Auto-suggest models
class CatalogItem(BaseModel):
    """Individual catalog item from auto-suggest"""
    label: str = Field(..., description="Display label for the item")
    value: str = Field(..., description="Value of the item")
    heading: str = Field(..., description="Category heading in Thai")
    image: str = Field(..., description="Image URL path")
    index: int = Field(..., description="Index position in results")
    url: str = Field(..., description="Full URL to the catalog item")


class AutoSuggestResponse(BaseModel):
    """Response from auto-suggest API"""
    catalog: List[CatalogItem] = Field(default_factory=list, description="List of catalog suggestions")


# Notification models
class NotificationResponse(BaseModel):
    """Response from notification check API"""
    shopping: List = Field(default_factory=list, alias="_shopping", description="Shopping cart items")
    shopping_count: int = Field(default=0, alias="_shopping_count", description="Number of items in cart")
    sale: List = Field(default_factory=list, alias="_sale", description="Sale items")
    clear_single_cookie: bool = Field(default=False, alias="_clearSingleCookie", description="Cookie clear flag")

    class Config:
        populate_by_name = True


# Advertisement models
class AdvertisementResponse(BaseModel):
    """Response from universal ads API"""
    totallist: int = Field(default=0, description="Total number of ads")
    ads: Optional[List] = Field(default=None, description="List of advertisements")


# Search query models
class SearchQuery(BaseModel):
    """Search query parameters"""
    q: str = Field(..., description="Search query (what to search for)", min_length=1, max_length=256)
    w: Optional[str] = Field(default="", description="Location filter (where to search)", max_length=256)


class CatalogSearchQuery(BaseModel):
    """Catalog search query parameters"""
    qc: str = Field(..., description="Catalog search query", min_length=1, max_length=256)
    w: Optional[str] = Field(default="", description="Location filter", max_length=256)


class MapSearchQuery(BaseModel):
    """Map search query parameters"""
    qm: str = Field(..., description="Map search query", min_length=1, max_length=256)
    w: Optional[str] = Field(default="", description="Location filter", max_length=256)


# Error response model
class ErrorResponse(BaseModel):
    """Standard error response"""
    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(default=None, description="Detailed error information")
    status_code: int = Field(..., description="HTTP status code")


# Health check model
class HealthResponse(BaseModel):
    """Health check response"""
    status: str = Field(..., description="Service status")
    version: str = Field(..., description="API version")
    upstream: str = Field(..., description="Upstream service URL")
