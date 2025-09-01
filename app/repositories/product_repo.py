from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings
from app.models.product import Product
from bson.objectid import ObjectId

class ProductRepository:
    def __init__(self):
        self.client = AsyncIOMotorClient(settings.mongo_uri)
        self.db = self.client[settings.db_name]
        self.collection = self.db["products"]

    async def insert(self, product: Product):
        result = await self.collection.insert_one(product.dict(exclude={"id"}))
        product.id = str(result.inserted_id)
        return product

    async def update(self, product_id: str, data: dict):
        result = await self.collection.update_one(
            {"_id": ObjectId(product_id)}, {"$set": data}
        )
        if result.matched_count == 0:
            return None
        return await self.collection.find_one({"_id": ObjectId(product_id)})

    async def filter_by_price(self, min_price: float, max_price: float):
        cursor = self.collection.find({"price": {"$gt": min_price, "$lt": max_price}})
        return [Product(**doc) async for doc in cursor]
