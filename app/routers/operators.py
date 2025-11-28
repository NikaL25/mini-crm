from fastapi import APIRouter
from sqlalchemy.future import select
from typing import List
from app.schemas import OperatorCreate, OperatorRead
from app.models import Operator
from app.database import async_session

router = APIRouter()

@router.post("/", response_model=OperatorRead)
async def create_operator(operator: OperatorCreate):
    async with async_session() as session:
        op = Operator(**operator.dict())
        session.add(op)
        await session.commit()
        await session.refresh(op)
        return op

@router.get("/", response_model=List[OperatorRead])
async def list_operators():
    async with async_session() as session:
        result = await session.execute(select(Operator))
        return result.scalars().all()
