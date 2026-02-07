"""
{Resource} Service

Business logic for {resource} operations.
"""

from typing import List, Optional, Tuple

from sqlalchemy.ext.asyncio import AsyncSession

from .models import {Resource}
from .schemas import {Resource}Create, {Resource}Update
from .repository import {Resource}Repository


class {Resource}Service:
    """Service class for {resource} business logic."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = {Resource}Repository(db)

    async def list(
        self,
        skip: int = 0,
        limit: int = 20,
        search: Optional[str] = None,
        user_id: Optional[int] = None,
    ) -> Tuple[List[{Resource}], int]:
        """List {resources} with pagination and optional search."""
        return await self.repository.list(
            skip=skip,
            limit=limit,
            search=search,
            user_id=user_id,
        )

    async def get(self, {resource}_id: int, user_id: Optional[int] = None) -> Optional[{Resource}]:
        """Get a single {resource} by ID."""
        return await self.repository.get({resource}_id, user_id=user_id)

    async def create(self, data: {Resource}Create, user_id: int) -> {Resource}:
        """Create a new {resource}."""
        return await self.repository.create(data, user_id=user_id)

    async def update(
        self,
        {resource}_id: int,
        data: {Resource}Update,
        user_id: Optional[int] = None,
    ) -> Optional[{Resource}]:
        """Update an existing {resource}."""
        item = await self.repository.get({resource}_id, user_id=user_id)
        if not item:
            return None
        return await self.repository.update(item, data)

    async def delete(self, {resource}_id: int, user_id: Optional[int] = None) -> bool:
        """Delete a {resource}."""
        item = await self.repository.get({resource}_id, user_id=user_id)
        if not item:
            return False
        await self.repository.delete(item)
        return True
