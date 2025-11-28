from fastapi import APIRouter
from app.schemas import ContactCreate, ContactRead
from app.models import Lead, Contact, Source
from app.database import async_session
from app.services.assignment import assign_operator
from sqlalchemy.future import select

router = APIRouter()

@router.post("/", response_model=ContactRead)
async def create_contact(contact: ContactCreate):
    async with async_session() as session:
        result = await session.execute(select(Lead).where(Lead.external_id==contact.external_id))
        lead = result.scalar()
        if not lead:
            lead = Lead(external_id=contact.external_id)
            session.add(lead)
            await session.commit()
            await session.refresh(lead)

        result = await session.execute(select(Source).where(Source.id==contact.source_id))
        source = result.scalar()
        if not source:
            return {"error": "Source not found"}

        operator = await assign_operator(session, contact.source_id)

        new_contact = Contact(
            lead_id=lead.id,
            source_id=source.id,
            operator_id=operator.id if operator else None,
            payload=contact.payload
        )
        session.add(new_contact)
        await session.commit()
        await session.refresh(new_contact)
        return new_contact
