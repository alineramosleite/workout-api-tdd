import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_create_product():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/products", json={"name": "Produto A", "price": 100})
        assert response.status_code == 200
        assert response.json()["name"] == "Produto A"

@pytest.mark.asyncio
async def test_update_not_found():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.patch("/products/000000000000000000000000", json={"price": 200})
        assert response.status_code == 404

@pytest.mark.asyncio
async def test_filter_products():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/products?price_min=50&price_max=150")
        assert response.status_code == 200
