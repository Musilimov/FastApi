from pydantic import BaseModel

class ProductSchema(BaseModel):
    name: str
    category: str
    min_price: float
    max_price: float
    rating: float
    reviews_count: int

    class Config:
        orm_mode = True
