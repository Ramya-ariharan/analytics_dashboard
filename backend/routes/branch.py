from fastapi import APIRouter, HTTPException
from backend.database import SessionLocal
from backend.models.branch import Branch
from backend.schemas.branch import BranchCreate

from backend.models.city import City


router = APIRouter(prefix="/branches", tags=["Branches"])


@router.post("/")
def create_branch(branch: BranchCreate):
    db = SessionLocal()
    city=db.query(City).filter(City.city_name==branch.city).first()

    if not city:
        raise HTTPException(status_code=404, detail="City not found")


    new_branch = Branch(
        branch_name=branch.branch_name,
        city_id=city.id,
        manager_name=branch.manager_name
    )

    db.add(new_branch)
    db.commit()
    db.refresh(new_branch)

    return new_branch


@router.get("/")
def get_all_branches():
    db = SessionLocal()
    return db.query(Branch).all()


@router.get("/{branch_id}")
def get_branch(branch_id: int):
    db = SessionLocal()

    branch = db.query(Branch).filter(Branch.id == branch_id).first()

    if not branch:
        raise HTTPException(status_code=404, detail="Branch not found")

    return branch


@router.put("/{branch_id}")
def update_branch(branch_id: int, branch_data: BranchCreate):
    db = SessionLocal()

    branch = db.query(Branch).filter(Branch.id == branch_id).first()

    if not branch:
        raise HTTPException(status_code=404, detail="Branch not found")

    branch.branch_name = branch_data.branch_name
    branch.city_id = branch_data.city_id
    branch.manager_name = branch_data.manager_name

    db.commit()
    db.refresh(branch)

    return branch


@router.delete("/{branch_id}")
def delete_branch(branch_id: int):
    db = SessionLocal()

    branch = db.query(Branch).filter(Branch.id == branch_id).first()

    if not branch:
        raise HTTPException(status_code=404, detail="Branch not found")

    db.delete(branch)
    db.commit()

    return {"message": "Branch deleted successfully"}



@router.get("/city/{city_name}")
def get_branches_by_city(city_name: str):
    db = SessionLocal()

    city = db.query(City).filter(City.city_name == city_name).first()

    if not city:
        raise HTTPException(status_code=404, detail="City not found")

    branches = db.query(Branch).filter(Branch.city_id == city.id).all()

    return branches