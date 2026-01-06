from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.database.postgres import close_postgres, init_postgres
from src.routes.product_routes import product_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_postgres()
    yield
    await close_postgres()


app = FastAPI(lifespan=lifespan, title="Async FastAPI PostgreSQL Inventory Manager")
app.include_router(product_router)
