from pydantic import BaseModel


class BranchCreate(BaseModel):
    branch_name: str
    city: str
    manager_name: str


class BranchResponse(BranchCreate):
    id: int
    status: str

    class Config:
        from_attributes = True