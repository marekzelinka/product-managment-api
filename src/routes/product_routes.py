from typing import Annotated

from fastapi import APIRouter, Body, HTTPException, Path, Query, status
from loguru import logger

from src.database.postgres import DatabasePoolDep
from src.models.product_models import (
    Product,
    ProductCreate,
    ProductStockUpdate,
    ProductUpdate,
)

product_router = APIRouter(prefix="/products", tags=["products"])


@product_router.post("/", status_code=status.HTTP_201_CREATED, response_model=Product)
async def create_product(
    *, db_pool: DatabasePoolDep, product: Annotated[ProductCreate, Body]
):
    query = """
    INSERT INTO products (name, price, quantity, description)
    VALUES ($1, $2, $3, $4)
    RETURNING id, name, price, quantity, description
    """
    async with db_pool.acquire() as conn:
        result = await conn.fetchrow(
            query,
            product.name,
            product.price,
            product.quantity,
            product.description,
        )
        if not result:
            logger.error("Failed to create product")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to create product",
            )
        return Product(**dict(result))


@product_router.get("/", response_model=list[Product])
async def read_products(
    *,
    db_pool: DatabasePoolDep,
):
    query = "SELECT id, name, price, quantity, description FROM products"
    async with db_pool.acquire() as conn:
        results = await conn.fetch(query)
        return [Product(**dict(result)) for result in results]


@product_router.get("/{product_id}", response_model=Product)
async def read_product(
    *,
    db_pool: DatabasePoolDep,
    product_id: Annotated[int, Path(ge=1)],
):
    query = "SELECT id, name, price, quantity, description FROM products WHERE id = $1"
    async with db_pool.acquire() as conn:
        result = await conn.fetchrow(query, product_id)
        if not result:
            logger.warning(f"Product with ID {product_id} not found")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Product not found"
            )
        return Product(**dict(result))


@product_router.get("/filter/price", response_model=list[Product])
async def read_filter_products(
    *,
    db_pool: DatabasePoolDep,
    min_price: Annotated[float, Query()],
    max_price: Annotated[float, Query()],
):
    query = """
    SELECT id, name, price, quantity, description
    FROM products
    WHERE price BETWEEN $1 AND $2
    """
    async with db_pool.acquire() as conn:
        results = await conn.fetch(query, min_price, max_price)
        return [Product(**dict(result)) for result in results]


@product_router.put("/{product_id}", response_model=Product)
async def update_product(
    *,
    db_pool: DatabasePoolDep,
    product_id: Annotated[int, Path(ge=1)],
    product: Annotated[ProductUpdate, Body()],
):
    query = """
    UPDATE products
    SET name = COALESCE($1, name),
        price = COALESCE($2, price),
        quantity = COALESCE($3, quantity),
        description = COALESCE($4, description)
    WHERE id = $5
    RETURNING id, name, price, quantity, description
    """
    async with db_pool.acquire() as conn:
        result = await conn.fetchrow(
            query,
            product.name,
            product.price,
            product.quantity,
            product.description,
            product_id,
        )
        if result:
            return Product(**dict(result))
        else:
            logger.warning(f"Product with ID {product_id} not found for update")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Product not found"
            )


@product_router.patch("/{product_id}/stock", response_model=Product)
async def update_product_stock(
    *,
    db_pool: DatabasePoolDep,
    product_id: Annotated[int, Path(ge=1)],
    stock: Annotated[ProductStockUpdate, Body()],
):
    query = """
    UPDATE products
    SET quantity = $1
    WHERE id = $2
    RETURNING id, name, price, quantity, description
    """
    async with db_pool.acquire() as conn:
        result = await conn.fetchrow(query, stock.quantity, product_id)
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Product not found"
            )
        return Product(**dict(result))


@product_router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(
    *, db_pool: DatabasePoolDep, product_id: Annotated[int, Path(ge=1)]
):
    query = "DELETE FROM products WHERE id = $1 RETURNING id"
    async with db_pool.acquire() as conn:
        result = await conn.fetchrow(query, product_id)
        if not result:
            logger.warning(f"Product with ID {product_id} not found for deletion")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Product not found"
            )
