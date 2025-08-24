# FastAPI Demo with Postgres, REST Principles, and Separation of Concerns

This example demonstrates:

- Connecting FastAPI to a Postgres database
- Full REST endpoints (CRUD)
- Separation of concerns using services and selectors

## File: main.py

```python
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import Column, Integer, String
from pydantic import BaseModel
import asyncio

DATABASE_URL = "postgresql+asyncpg://user:password@localhost:5432/mydb"

engine = create_async_engine(DATABASE_URL, echo=True)
async_session = async_sessionmaker(engine, expire_on_commit=False)
Base = declarative_base()

# --- Models ---
class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String, nullable=True)

# --- Schemas ---
class ItemCreate(BaseModel):
    name: str
    description: str | None = None

class ItemRead(ItemCreate):
    id: int
    class Config:
        orm_mode = True

# --- Services ---
class ItemService:
    @staticmethod
    async def create_item(db: AsyncSession, item: ItemCreate) -> Item:
        db_item = Item(**item.dict())
        db.add(db_item)
        await db.commit()
        await db.refresh(db_item)
        return db_item

    @staticmethod
    async def update_item(db: AsyncSession, item_id: int, item: ItemCreate) -> Item:
        db_item = await db.get(Item, item_id)
        if not db_item:
            raise HTTPException(status_code=404, detail="Item not found")
        db_item.name = item.name
        db_item.description = item.description
        await db.commit()
        await db.refresh(db_item)
        return db_item

    @staticmethod
    async def delete_item(db: AsyncSession, item_id: int):
        db_item = await db.get(Item, item_id)
        if not db_item:
            raise HTTPException(status_code=404, detail="Item not found")
        await db.delete(db_item)
        await db.commit()

# --- Selectors ---
class ItemSelector:
    @staticmethod
    async def get_item(db: AsyncSession, item_id: int) -> Item:
        item = await db.get(Item, item_id)
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
        return item

    @staticmethod
    async def list_items(db: AsyncSession) -> list[Item]:
        result = await db.execute("""SELECT * FROM items""")
        return result.scalars().all()

# --- Dependency ---
async def get_db():
    async with async_session() as session:
        yield session

# --- FastAPI App ---
app = FastAPI()

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# --- REST Endpoints ---
@app.post("/items/", response_model=ItemRead)
async def create_item(item: ItemCreate, db: AsyncSession = Depends(get_db)):
    return await ItemService.create_item(db, item)

@app.get("/items/{item_id}", response_model=ItemRead)
async def read_item(item_id: int, db: AsyncSession = Depends(get_db)):
    return await ItemSelector.get_item(db, item_id)

@app.get("/items/", response_model=list[ItemRead])
async def list_items(db: AsyncSession = Depends(get_db)):
    items = await ItemSelector.list_items(db)
    return items

@app.put("/items/{item_id}", response_model=ItemRead)
async def update_item(item_id: int, item: ItemCreate, db: AsyncSession = Depends(get_db)):
    return await ItemService.update_item(db, item_id, item)

@app.delete("/items/{item_id}")
async def delete_item(item_id: int, db: AsyncSession = Depends(get_db)):
    await ItemService.delete_item(db, item_id)
    return {"ok": True}
```

---

- Replace `DATABASE_URL` with your actual Postgres credentials.
- Run with: `uvicorn main:app --reload`
- This structure demonstrates REST (CRUD), async DB, and separation of concerns.
