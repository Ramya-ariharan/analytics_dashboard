from fastapi import FastAPI
from .database import engine, Base
from .routes.city import router as city_router
from .routes.branch import router as branch_router
from .routes.revenue import router as revenue_router
import backend.models

Base.metadata.create_all(bind=engine)

app = FastAPI(title="BranchPulse AI")

app.include_router(city_router)
app.include_router(branch_router)
app.include_router(revenue_router)


@app.get("/")
def home():
    return {"message": "BranchPulse AI Backend Running"}

