from sqlalchemy import Column, Integer, String, ForeignKey
from backend.database import Base


class Branch(Base):
    __tablename__ = "branches"

    id = Column(Integer, primary_key=True, index=True)
    branch_name = Column(String, nullable=False)
    city_id = Column(Integer, ForeignKey("cities.id"))
    manager_name = Column(String, nullable=False)
    status = Column(String, default="Active")