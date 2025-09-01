from fastapi import APIRouter, HTTPException
from app.models.product import Product
from app.services.product_service import ProductService

router = APIRouter()
service = ProductService()

@router.post("/products")
async def create_product(product: Product):
    try:
        result = await service.create_product(product)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/products/{product_id}")
async def update_product(product_id: str, data: dict):
    try:
        result = await service.update_product(product_id, data)
        return result
    except LookupError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/products")
async def filter_products(price_min: float, price_max: float):
    products = await service.filter_products(price_min, price_max)
    return products
