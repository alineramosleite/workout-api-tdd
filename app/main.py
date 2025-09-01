from fastapi import FastAPI
from app.api.routes import product_routes

app = FastAPI()
app.include_router(product_routes.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}
