import asyncio
from fastapi import FastAPI
from app.database import init_db
from app.routers import operators, sources, leads, contacts, stats

app = FastAPI(title="Mini-CRM")

# Подключаем роутеры
app.include_router(operators.router, prefix="/operators", tags=["Operators"])
app.include_router(sources.router, prefix="/sources", tags=["Sources"])
app.include_router(leads.router, prefix="/leads", tags=["Leads"])
app.include_router(contacts.router, prefix="/contacts", tags=["Contacts"])
app.include_router(stats.router, prefix="/stats", tags=["Stats"])

# Создаём таблицы при старте
@app.on_event("startup")
async def on_startup():
    await init_db()
