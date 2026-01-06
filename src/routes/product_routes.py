from typing import Annotated

from fastapi import APIRouter, Body, HTTPException, status
from loguru import logger

from src.database.postgres import DatabasePoolDep
from src.models.product_models import Product, ProductCreate

product_router = APIRouter(prefix="/products", tags=["products"])


@product_router.post("/", status_code=status.HTTP_201_CREATED, response_model=Product)
async def create_product(
    *, db_pool: DatabasePoolDep, product: Annotated[ProductCreate, Body()]
):
    """
    Create a new product.

    Parameters
    ----------
    product : ProductCreate
        The product details to create.
    db_pool : asyncpg.Pool
        Database connection pool injected by depedency.

    Returns
    -------
    Product
        The newly created product.
    """
    query = """
    INSERT INTO products (name, price, quantity, description)
    VALUES ($1, $2, $3, $4)
    RETURNING id, name, price, quantity, description
    """
    try:
        async with db_pool.acquire() as conn:
            result = await conn.fetchrow(
                query,
                product.name,
                product.price,
                product.quantity,
                product.description,
            )

        if result:
            return Product(**dict(result))
        else:
            logger.error("Failed to create product")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to create product",
            )
    except Exception as e:
        logger.error(f"Error during product creation: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server serror during product creation",
        )
