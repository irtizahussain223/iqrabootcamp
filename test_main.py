import pytest
from httpx import AsyncClient
from main import app

import asyncio
import sys
import os

import pytest

import sqlalchemy
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from main import Base, get_db

DATABASE_URL = "sqlite+aiosqlite:///:memory:"

engine_test = create_async_engine(DATABASE_URL, echo=False)
TestingSessionLocal = sessionmaker(
    autocommit=False, autoflush=False, bind=engine_test, class_=AsyncSession
)


@pytest.fixture(scope="module")
async def async_client():
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async def override_get_db():
        async with TestingSessionLocal() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.mark.asyncio
async def test_create_and_read_item(async_client):
    # Create
    response = await async_client.post(
        "/items/", json={"name": "Test", "description": "Desc"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test"
    item_id = data["id"]
    # Read
    response = await async_client.get(f"/items/{item_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test"


@pytest.mark.asyncio
async def test_update_and_delete_item(async_client):
    # Create
    response = await async_client.post(
        "/items/", json={"name": "ToUpdate", "description": "Desc"}
    )
    item_id = response.json()["id"]
    # Update
    response = await async_client.put(
        f"/items/{item_id}", json={"name": "Updated", "description": "NewDesc"}
    )
    assert response.status_code == 200
    assert response.json()["name"] == "Updated"
    # Delete
    response = await async_client.delete(f"/items/{item_id}")
    assert response.status_code == 200
    # Confirm delete
    response = await async_client.get(f"/items/{item_id}")
    assert response.status_code == 404
