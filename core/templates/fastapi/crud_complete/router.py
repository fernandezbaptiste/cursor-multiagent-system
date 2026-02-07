"""
{Resource} API Router

Endpoints for {resource} management.
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.auth import get_current_user
from app.models.user import User

from .schemas import (
    {Resource}Create,
    {Resource}Update,
    {Resource}Response,
    {Resource}ListResponse,
)
from .service import {Resource}Service

router = APIRouter(prefix="/{resources}", tags=["{Resources}"])


@router.get("", response_model={Resource}ListResponse)
async def list_{resources}(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    search: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """List all {resources} with pagination."""
    service = {Resource}Service(db)
    items, total = await service.list(
        skip=skip,
        limit=limit,
        search=search,
        user_id=current_user.id,
    )
    return {Resource}ListResponse(
        items=items,
        total=total,
        skip=skip,
        limit=limit,
    )


@router.get("/{{{resource}_id}}", response_model={Resource}Response)
async def get_{resource}(
    {resource}_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get a specific {resource} by ID."""
    service = {Resource}Service(db)
    item = await service.get({resource}_id, user_id=current_user.id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="{Resource} not found",
        )
    return item


@router.post("", response_model={Resource}Response, status_code=status.HTTP_201_CREATED)
async def create_{resource}(
    data: {Resource}Create,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Create a new {resource}."""
    service = {Resource}Service(db)
    return await service.create(data, user_id=current_user.id)


@router.put("/{{{resource}_id}}", response_model={Resource}Response)
async def update_{resource}(
    {resource}_id: int,
    data: {Resource}Update,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Update an existing {resource}."""
    service = {Resource}Service(db)
    item = await service.update({resource}_id, data, user_id=current_user.id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="{Resource} not found",
        )
    return item


@router.delete("/{{{resource}_id}}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_{resource}(
    {resource}_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Delete a {resource}."""
    service = {Resource}Service(db)
    deleted = await service.delete({resource}_id, user_id=current_user.id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="{Resource} not found",
        )
