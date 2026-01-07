from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field


class Product(BaseModel):
    """
    Represents the product table in the database.
    """

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    price: float
    quantity: int
    description: str | None


class ProductCreate(BaseModel):
    """
    Represents the required fields to create a new product.
    """

    name: str
    price: Annotated[float, Field(ge=0)]
    quantity: Annotated[int, Field(ge=0)]
    description: Annotated[str | None, Field(max_length=255)] = None


class ProductUpdate(BaseModel):
    """
    Represents optional fields to update an existing product.
    Allows partial updates.
    """

    name: str | None = None
    price: Annotated[float | None, Field(ge=0)] = None
    quantity: Annotated[int | None, Field(ge=0)] = None
    description: Annotated[str | None, Field(max_length=255)] = None


class ProductStockUpdate(BaseModel):
    """
    Represents the stock update for a product's quantity.
    """

    quantity: Annotated[int, Field(ge=0)]
