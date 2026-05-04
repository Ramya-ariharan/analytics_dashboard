from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date
from sqlalchemy import func

from backend.database import get_db
from backend.models.city import City
from backend.models.revenue import Revenue
from backend.models.branch import Branch
from backend.schemas.revenue import RevenueCreate

router = APIRouter(prefix="/revenues", tags=["Revenues"])


# ✅ CREATE
@router.post("/")
def create_revenue(revenue: RevenueCreate, db: Session = Depends(get_db)):
    branch = db.query(Branch).filter(
        Branch.branch_name == revenue.branch_name
    ).first()

    if not branch:
        raise HTTPException(status_code=404, detail="Branch not found")

    new_revenue = Revenue(
        branch_id=branch.id,
        category=revenue.category,
        brand=revenue.brand,
        dealer=revenue.dealer,
        amount=revenue.amount,
        transaction_date=revenue.transaction_date
    )

    db.add(new_revenue)
    db.commit()
    db.refresh(new_revenue)

    return new_revenue


# ✅ FILTER
@router.get("/filter")
def filter_revenues(
    branch_name: Optional[str] = None,
    city_name: Optional[str] = None,
    category: Optional[str] = None,
    brand: Optional[str] = None,
    dealer: Optional[str] = None,
    amount_gt: Optional[float] = None,
    amount_lt: Optional[float] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: Session = Depends(get_db)
):
    query = (
        db.query(Revenue)
        .join(Branch, Revenue.branch_id == Branch.id)
        .join(City, Branch.city_id == City.id)
    )

    if branch_name:
        query = query.filter(Branch.branch_name.ilike(f"%{branch_name}%"))

    if city_name:
        query = query.filter(City.city_name.ilike(f"%{city_name}%"))

    if category:
        query = query.filter(Revenue.category.ilike(f"%{category}%"))

    if brand:
        query = query.filter(Revenue.brand.ilike(f"%{brand}%"))

    if dealer:
        query = query.filter(Revenue.dealer.ilike(f"%{dealer}%"))

    if amount_gt:
        query = query.filter(Revenue.amount >= amount_gt)

    if amount_lt:
        query = query.filter(Revenue.amount <= amount_lt)

    if start_date:
        query = query.filter(Revenue.transaction_date >= start_date)

    if end_date:
        query = query.filter(Revenue.transaction_date <= end_date)

    return query.limit(100).all()


# ✅ ANALYTICS
@router.get("/branch-revenue")
def branch_revenue(db: Session = Depends(get_db)):
    result = (
        db.query(
            Revenue.branch_id,
            Branch.branch_name,
            func.sum(Revenue.amount).label("total_revenue")
        )
        .select_from(Revenue)
        .join(Branch, Revenue.branch_id == Branch.id)
        .group_by(Revenue.branch_id, Branch.branch_name)
        .order_by(func.sum(Revenue.amount).desc())
        .all()
    )

    return [
        {
            "branch_id": r[0],
            "branch_name": r[1],
            "total_revenue": float(r[2])
        }
        for r in result
    ]


# ✅ GET ALL
@router.get("/")
def get_all_revenues(db: Session = Depends(get_db)):
    return db.query(Revenue).all()


# ✅ GET ONE
@router.get("/{revenue_id}")
def get_revenue(revenue_id: int, db: Session = Depends(get_db)):
    revenue = db.query(Revenue).filter(
        Revenue.id == revenue_id
    ).first()

    if not revenue:
        raise HTTPException(status_code=404, detail="Revenue not found")

    return revenue


# ✅ DELETE
@router.delete("/{revenue_id}")
def delete_revenue(revenue_id: int, db: Session = Depends(get_db)):
    revenue = db.query(Revenue).filter(
        Revenue.id == revenue_id
    ).first()

    if not revenue:
        raise HTTPException(status_code=404, detail="Revenue not found")

    db.delete(revenue)
    db.commit()

    return {"message": "Revenue deleted successfully"}