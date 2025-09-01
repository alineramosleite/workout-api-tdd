from app.repositories.product_repo import ProductRepository
from app.models.product import Product
from datetime import datetime

class ProductService:
    def __init__(self):
        self.repo = ProductRepository()

    async def create_product(self, product: Product):
        try:
            return await self.repo.insert(product)
        except Exception:
            raise ValueError("Erro ao inserir produto")

    async def update_product(self, product_id: str, data: dict):
        data["updated_at"] = data.get("updated_at") or datetime.utcnow()
        product = await self.repo.update(product_id, data)
        if not product:
            raise LookupError("Produto não encontrado")
        return product

    async def filter_products(self, min_price: float, max_price: float):
        return await self.repo.filter_by_price(min_price, max_price)
