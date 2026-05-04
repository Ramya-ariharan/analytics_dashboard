from pydantic import BaseModel
from datetime import date


class RevenueCreate(BaseModel):
    branch_name: str
    category: str
    brand: str
    dealer: str
    amount: float
    transaction_date: date


class RevenueResponse(RevenueCreate):
    id: int

    class Config:
        from_attributes = True

        