from fastapi import APIRouter
from sqlalchemy.future import select
from app.models import Contact
from app.database import async_session

router = APIRouter()

@router.get("/")
async def stats():
    async with async_session() as session:
        result = await session.execute(select(Contact))
        contacts = result.scalars().all()
        summary = {}
        for c in contacts:
            op_id = c.operator_id or "unassigned"
            summary[op_id] = summary.get(op_id, 0) + 1
        return summary
