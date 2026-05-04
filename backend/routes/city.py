from fastapi import APIRouter, HTTPException
from backend.database import SessionLocal
from backend.models.city import City
from backend.schemas.city import CityCreate



router = APIRouter(prefix="/cities", tags=["Cities"])


@router.post("/")
def create_city(city: CityCreate):
    db = SessionLocal()

    new_city = City(city_name=city.city_name)

    db.add(new_city)
    db.commit()
    db.refresh(new_city)

    return new_city


@router.get("/")
def get_all_cities():
    db = SessionLocal()
    return db.query(City).all()


@router.get("/{city_id}")
def get_city(city_id: int):
    db = SessionLocal()

    city = db.query(City).filter(City.id == city_id).first()

    if not city:
        raise HTTPException(status_code=404, detail="City not found")

    return city


@router.put("/{city_id}")
def update_city(city_id: int, city_data: CityCreate):
    db = SessionLocal()

    city = db.query(City).filter(City.id == city_id).first()

    if not city:
        raise HTTPException(status_code=404, detail="City not found")

    city.city_name = city_data.city_name

    db.commit()
    db.refresh(city)

    return city


@router.delete("/{city_id}")
def delete_city(city_id: int):
    db = SessionLocal()

    city = db.query(City).filter(City.id == city_id).first()

    if not city:
        raise HTTPException(status_code=404, detail="City not found")

    db.delete(city)
    db.commit()

    return {"message": "City deleted successfully"}

