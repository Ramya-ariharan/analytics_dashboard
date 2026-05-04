from sqlalchemy import Column, Integer, String, ForeignKey, Numeric, Date
from backend.database import Base


class Revenue(Base):
    __tablename__ = "revenues"

    id = Column(Integer, primary_key=True, index=True)
    branch_id = Column(Integer, ForeignKey("branches.id"))
    category = Column(String, nullable=False)
    brand = Column(String, nullable=False)
    dealer = Column(String, nullable=False)
    amount = Column(Numeric(12, 2), nullable=False)
    transaction_date = Column(Date, nullable=False)