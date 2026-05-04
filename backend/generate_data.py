import random
from datetime import datetime, timedelta
import json

branches = [7, 8, 9, 10, 11, 12, 13]

categories = {
    "Electronics": ["Samsung", "Sony", "LG", "Apple", "Dell", "OnePlus"],
    "Furniture": ["Ikea", "UrbanLadder", "Pepperfry"],
    "Clothing": ["Zara", "H&M", "Levis"],
    "Groceries": ["Tata", "Aashirvaad"]
}

dealers = [
    "ABC Traders", "XYZ Distributors", "HomeNeeds",
    "ElectroWorld", "FashionHub", "SuperMart",
    "TechStore", "DailyNeeds"
]

def random_date():
    start_date = datetime(2026, 1, 1)
    return start_date + timedelta(days=random.randint(0, 90))

data = []

for _ in range(1000):  # change number if needed
    category = random.choice(list(categories.keys()))
    brand = random.choice(categories[category])

    row = {
        "branch_id": random.choice(branches),
        "category": category,
        "brand": brand,
        "dealer": random.choice(dealers),
        "amount": round(random.uniform(5000, 100000), 2),
        "transaction_date": random_date().strftime("%Y-%m-%d")
    }

    data.append(row)

# Save to file
with open("revenues.json", "w") as f:
    json.dump(data, f, indent=2)

print("✅ 1000 records generated in revenues.json")