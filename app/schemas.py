
"""
Pydantic schemas for Event request validation and responses.
"""

from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class EventCreate(BaseModel):
    """Schema for creating a new event."""

    title: str = Field(
        min_length=1,
        max_length=150,
    )

    description: str | None = None

    event_date: datetime

    location: str = Field(
        min_length=1,
        max_length=200,
    )

    max_capacity: int = Field(
        gt=0,
    )


class EventUpdate(BaseModel):
    """Schema for updating an existing event."""

    title: str | None = Field(
        default=None,
        min_length=1,
        max_length=150,
    )

    description: str | None = None

    event_date: datetime | None = None

    location: str | None = Field(
        default=None,
        min_length=1,
        max_length=200,
    )

    max_capacity: int | None = Field(
        default=None,
        gt=0,
    )


class EventResponse(BaseModel):
    """Schema for returning event data."""

    id: int
    title: str
    description: str | None
    event_date: datetime
    location: str
    max_capacity: int

    model_config = ConfigDict(from_attributes=True)
