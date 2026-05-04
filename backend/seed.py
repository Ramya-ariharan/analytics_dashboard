# import json

# from backend.database import engine, Base

# # create tables
# Base.metadata.create_all(bind=engine)


# from backend.models.revenue import Revenue
# from backend.database import SessionLocal
# import os

# db = SessionLocal()



# file_path = os.path.join(os.path.dirname(__file__), "revenues.json")
# print(file_path)
# with open(file_path) as f:
#     data = json.load(f)

# for item in data:
#     revenue = Revenue(**item)
#     db.add(revenue)
# print("successfully created")


# #to run python -m backend.seed

# db.commit()
# db.close()




from backend.database import engine, Base, SessionLocal
from backend.models.revenue import Revenue
import json

# ✅ STEP 1: create tables
Base.metadata.create_all(bind=engine)

# ✅ STEP 2: create DB session
db = SessionLocal()

# ✅ STEP 3: load data
with open("backend/revenues.json") as f:
    data = json.load(f)

# ✅ STEP 4: insert
for item in data:
    revenue = Revenue(**item)
    db.add(revenue)

db.commit()
db.close()

print("✅ Data inserted successfully")