from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.database import DbSession
from app.db_models import ThingRecord  # replace with real model names
from app.models import Thing, ThingCreate

router = APIRouter(prefix="/things", tags=["things"])


@router.get("", response_model=list[Thing])
def list_things(db: DbSession) -> list[ThingRecord]:
    return list(db.scalars(select(ThingRecord).order_by(ThingRecord.id)))


@router.post("", response_model=Thing, status_code=status.HTTP_201_CREATED)
def create_thing(payload: ThingCreate, db: DbSession) -> ThingRecord:
    record = ThingRecord(**payload.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.get("/{thing_id}", response_model=Thing)
def get_thing(thing_id: int, db: DbSession) -> ThingRecord:
    record = db.get(ThingRecord, thing_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Thing not found")
    return record
