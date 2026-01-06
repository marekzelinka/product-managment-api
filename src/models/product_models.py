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
    price: float = Field(ge=0)
    quantity: int = Field(ge=0)
    description: str | None = Field(None, max_length=255)


class ProductUpdate(BaseModel):
    """
    Represents optional fields to update an existing product.
    Allows partial updates.
    """

    name: str | None = None
    price: float | None = Field(None, ge=0)
    quantity: int | None = Field(None, ge=0)
    description: str | None = Field(None, max_length=255)


class ProductStockUpdate(BaseModel):
    """
    Represents the stock update for a product's quantity.
    """

    quantity: int = Field(ge=0)
