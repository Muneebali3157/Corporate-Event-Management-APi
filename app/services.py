
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models import Event
from app.schemas import EventCreate, EventUpdate


# CREATE EVENT
async def create_event(db: AsyncSession, event: EventCreate):
    new_event = Event(**event.model_dump())

    db.add(new_event)
    await db.commit()
    await db.refresh(new_event)

    return new_event


# GET ALL EVENTS
async def get_all_events(db: AsyncSession):
    result = await db.execute(select(Event))
    events = result.scalars().all()

    return events


# GET EVENT BY ID
async def get_event_by_id(db: AsyncSession, event_id: int):
    result = await db.execute(
        select(Event).where(Event.id == event_id)
    )

    event = result.scalar_one_or_none()

    return event


# UPDATE EVENT
async def update_event(
    db: AsyncSession,
    event_id: int,
    event_data: EventUpdate
):
    result = await db.execute(
        select(Event).where(Event.id == event_id)
    )

    existing_event = result.scalar_one_or_none()

    if existing_event is None:
        return None

    update_data = event_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(existing_event, key, value)

    await db.commit()
    await db.refresh(existing_event)

    return existing_event


# DELETE EVENT
async def delete_event(db: AsyncSession, event_id: int):
    result = await db.execute(
        select(Event).where(Event.id == event_id)
    )

    existing_event = result.scalar_one_or_none()

    if existing_event is None:
        return None

    await db.delete(existing_event)
    await db.commit()

    return existing_event
