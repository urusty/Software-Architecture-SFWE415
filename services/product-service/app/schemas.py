from pydantic import BaseModel, ConfigDict, Field


class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str
    category_id: str
    price_minor: int = Field(ge=0, description="Price in minor currency units, e.g. cents")
    currency: str
    stock: int = Field(ge=0)


class ProductPage(BaseModel):
    items: list[ProductOut]
    page: int
    page_size: int
    total: int
