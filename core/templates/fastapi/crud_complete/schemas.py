"""
{Resource} Pydantic Schemas

Request/Response models for {resource} endpoints.
"""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class {Resource}Base(BaseModel):
    """Base schema with common fields."""
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    is_active: bool = Field(default=True)


class {Resource}Create({Resource}Base):
    """Schema for creating a new {resource}."""
    pass


class {Resource}Update(BaseModel):
    """Schema for updating a {resource}. All fields optional."""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    is_active: Optional[bool] = None


class {Resource}Response({Resource}Base):
    """Schema for {resource} response."""
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class {Resource}ListResponse(BaseModel):
    """Schema for paginated list response."""
    items: List[{Resource}Response]
    total: int
    skip: int
    limit: int
