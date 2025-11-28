from typing import List
from sqlalchemy import select, delete, update, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from . import models

# Operators
async def create_operator(db: AsyncSession, name: str, is_active: bool, capacity_limit: int):
    op = models.Operator(name=name, is_active=is_active, capacity_limit=capacity_limit)
    db.add(op)
    await db.commit()
    await db.refresh(op)
    return op

async def list_operators(db: AsyncSession) -> List[models.Operator]:
    q = select(models.Operator)
    res = await db.execute(q)
    return res.scalars().all()

async def get_operator(db: AsyncSession, operator_id: int):
    return await db.get(models.Operator, operator_id)

async def update_operator(db: AsyncSession, operator_id: int, **fields):
    if not fields:
        return await get_operator(db, operator_id)
    q = update(models.Operator).where(models.Operator.id == operator_id).values(**fields)
    await db.execute(q)
    await db.commit()
    return await get_operator(db, operator_id)

# Sources
async def create_source(db: AsyncSession, code: str, name: str = None):
    src = models.Source(code=code, name=name)
    db.add(src)
    await db.commit()
    await db.refresh(src)
    return src

async def list_sources(db: AsyncSession) -> List[models.Source]:
    q = select(models.Source)
    res = await db.execute(q)
    return res.scalars().all()

async def get_source_by_code(db: AsyncSession, code: str):
    q = select(models.Source).where(models.Source.code == code)
    res = await db.execute(q)
    return res.scalar_one_or_none()

async def get_source(db: AsyncSession, source_id: int):
    return await db.get(models.Source, source_id)

# OperatorSource assignments
async def set_source_operators(db: AsyncSession, source_id: int, items: List[dict]):
    # remove existing
    await db.execute(delete(models.OperatorSource).where(models.OperatorSource.source_id == source_id))
    # add new
    for it in items:
        os = models.OperatorSource(operator_id=it["operator_id"], source_id=source_id, weight=it["weight"])
        db.add(os)
    await db.commit()
    # return current
    q = select(models.OperatorSource).where(models.OperatorSource.source_id == source_id)
    r = await db.execute(q)
    return r.scalars().all()

async def get_operator_sources(db: AsyncSession, source_id: int):
    q = select(models.OperatorSource).where(models.OperatorSource.source_id == source_id).options(selectinload(models.OperatorSource.operator))
    r = await db.execute(q)
    return r.scalars().all()

# Leads
async def find_or_create_lead(db: AsyncSession, external_id: str | None, phone: str | None, email: str | None):
    # 1. exact external_id
    if external_id:
        q = select(models.Lead).where(models.Lead.external_id == external_id)
        r = await db.execute(q)
        lead = r.scalar_one_or_none()
        if lead:
            return lead
    # 2. phone
    if phone:
        q = select(models.Lead).where(models.Lead.phone == phone)
        r = await db.execute(q)
        lead = r.scalar_one_or_none()
        if lead:
            return lead
    # 3. email
    if email:
        q = select(models.Lead).where(models.Lead.email == email)
        r = await db.execute(q)
        lead = r.scalar_one_or_none()
        if lead:
            return lead
    # create
    new = models.Lead(external_id=external_id, phone=phone, email=email)
    db.add(new)
    await db.commit()
    await db.refresh(new)
    return new

async def list_leads(db: AsyncSession):
    q = select(models.Lead)
    r = await db.execute(q)
    return r.scalars().all()

# Contacts
async def create_contact(db: AsyncSession, lead_id: int, source_id: int, assigned_operator_id: int | None, payload):
    c = models.Contact(lead_id=lead_id, source_id=source_id, assigned_operator_id=assigned_operator_id, payload=payload)
    db.add(c)
    await db.commit()
    await db.refresh(c)
    return c

async def list_contacts(db: AsyncSession):
    q = select(models.Contact)
    r = await db.execute(q)
    return r.scalars().all()

async def count_active_contacts_for_operator(db: AsyncSession, operator_id: int):
    q = select(func.count()).select_from(models.Contact).where(
        models.Contact.assigned_operator_id == operator_id,
        models.Contact.status.in_(["open", "pending"])
    )
    r = await db.execute(q)
    return r.scalar_one()
