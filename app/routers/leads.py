from fastapi import APIRouter
from sqlalchemy.future import select
from typing import List
from app.models import Lead
from app.schemas import LeadRead
from app.database import async_session

router = APIRouter()

@router.get("/", response_model=List[LeadRead])
async def list_leads():
    async with async_session() as session:
        result = await session.execute(select(Lead))
        return result.scalars().all()
