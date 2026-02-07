"""
{Resource} Repository

Database operations for {resource} entity.
"""

from typing import List, Optional, Tuple

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import {Resource}
from .schemas import {Resource}Create, {Resource}Update


class {Resource}Repository:
    """Repository class for {resource} database operations."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def list(
        self,
        skip: int = 0,
        limit: int = 20,
        search: Optional[str] = None,
        user_id: Optional[int] = None,
    ) -> Tuple[List[{Resource}], int]:
        """List {resources} with pagination."""
        query = select({Resource})

        # Filter by user
        if user_id:
            query = query.where({Resource}.user_id == user_id)

        # Search filter
        if search:
            query = query.where({Resource}.name.ilike(f"%{search}%"))

        # Count total
        count_query = select(func.count()).select_from(query.subquery())
        total = await self.db.scalar(count_query) or 0

        # Apply pagination
        query = query.offset(skip).limit(limit).order_by({Resource}.created_at.desc())

        result = await self.db.execute(query)
        items = result.scalars().all()

        return list(items), total

    async def get(self, {resource}_id: int, user_id: Optional[int] = None) -> Optional[{Resource}]:
        """Get a single {resource} by ID."""
        query = select({Resource}).where({Resource}.id == {resource}_id)

        if user_id:
            query = query.where({Resource}.user_id == user_id)

        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    async def create(self, data: {Resource}Create, user_id: int) -> {Resource}:
        """Create a new {resource}."""
        item = {Resource}(**data.model_dump(), user_id=user_id)
        self.db.add(item)
        await self.db.commit()
        await self.db.refresh(item)
        return item

    async def update(self, item: {Resource}, data: {Resource}Update) -> {Resource}:
        """Update an existing {resource}."""
        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(item, field, value)

        await self.db.commit()
        await self.db.refresh(item)
        return item

    async def delete(self, item: {Resource}) -> None:
        """Delete a {resource}."""
        await self.db.delete(item)
        await self.db.commit()
