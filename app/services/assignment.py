import random
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models import OperatorSource, Operator

async def assign_operator(session: AsyncSession, source_id: int):
    result = await session.execute(
        select(OperatorSource).join(Operator).where(
            OperatorSource.source_id == source_id,
            Operator.active == True
        )
    )
    operator_sources = result.scalars().all()
    if not operator_sources:
        return None

    weights = [os.weight for os in operator_sources]
    selected = random.choices(operator_sources, weights=weights, k=1)[0]
    operator = selected.operator
    return operator
