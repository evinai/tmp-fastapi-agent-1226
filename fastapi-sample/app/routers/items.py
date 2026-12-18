from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.database import DbSession
from app.db_models import ItemRecord
from app.models import Item, ItemCreate

router = APIRouter(prefix="/items", tags=["items"])


@router.get("", response_model=list[Item])
def list_items(db: DbSession) -> list[ItemRecord]:
    return list(db.scalars(select(ItemRecord).order_by(ItemRecord.id)))


@router.post("", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate, db: DbSession) -> ItemRecord:
    record = ItemRecord(**payload.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.get("/{item_id}", response_model=Item)
def get_item(item_id: int, db: DbSession) -> ItemRecord:
    record = db.get(ItemRecord, item_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return record
