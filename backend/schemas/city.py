from pydantic import BaseModel


class CityCreate(BaseModel):
    city_name: str


class CityResponse(CityCreate):
    id: int

    class Config:
        from_attributes = True