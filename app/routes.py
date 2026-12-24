
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_db
from app.schemas import EventCreate, EventUpdate, EventResponse
from app import services

router = APIRouter(
    prefix="/events",
    tags=["Events"]
)


# CREATE EVENT
@router.post("/", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
async def create_event(
    event: EventCreate,
    db: AsyncSession = Depends(get_db)
):
    return await services.create_event(db, event)


# GET ALL EVENTS
@router.get("/", response_model=list[EventResponse])
async def get_all_events(
    db: AsyncSession = Depends(get_db)
):
    return await services.get_all_events(db)


# GET EVENT BY ID
@router.get("/{event_id}", response_model=EventResponse)
async def get_event_by_id(
    event_id: int,
    db: AsyncSession = Depends(get_db)
):
    event = await services.get_event_by_id(db, event_id)

    if event is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    return event


# UPDATE EVENT
@router.put("/{event_id}", response_model=EventResponse)
async def update_event(
    event_id: int,
    event_data: EventUpdate,
    db: AsyncSession = Depends(get_db)
):
    event = await services.update_event(db, event_id, event_data)

    if event is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    return event


# DELETE EVENT
@router.delete("/{event_id}")
async def delete_event(
    event_id: int,
    db: AsyncSession = Depends(get_db)
):
    event = await services.delete_event(db, event_id)

    if event is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    return {"message": "Event deleted successfully"}
