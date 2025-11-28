from fastapi import APIRouter, HTTPException
from typing import List
from sqlalchemy.future import select
from app.models import Source, OperatorSource, Operator
from app.schemas import SourceCreate, SourceRead, OperatorSourceCreate
from app.database import async_session

router = APIRouter()

@router.post("/", response_model=SourceRead)
async def create_source(source: SourceCreate):
    async with async_session() as session:
        s = Source(**source.dict())
        session.add(s)
        await session.commit()
        await session.refresh(s)
        return s

@router.get("/", response_model=List[SourceRead])
async def list_sources():
    async with async_session() as session:
        result = await session.execute(select(Source))
        return result.scalars().all()

@router.post("/{source_id}/operators")
async def add_operator_to_source(source_id: int, data: OperatorSourceCreate):
    async with async_session() as session:
        os_relation = OperatorSource(operator_id=data.operator_id, source_id=source_id, weight=data.weight)
        session.add(os_relation)
        await session.commit()
        await session.refresh(os_relation)
        return {"message": "Operator added to source"}
