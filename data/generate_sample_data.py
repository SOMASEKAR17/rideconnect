"""Generate a small synthetic dataset for RideConnect.

Places are approximate coordinates of common trips from VIT Vellore.
The data is made up and is only meant for testing matching and fare-split logic.
Run: python generate_sample_data.py
"""
import csv
import math
import random
from datetime import datetime, timedelta

random.seed(912)

PLACES = {
    "VIT Main Gate": (12.9692, 79.1559),
    "Katpadi Junction": (12.9716, 79.1371),
    "Vellore New Bus Stand": (12.9349, 79.1366),
    "CMC Hospital": (12.9248, 79.1353),
    "Green Circle": (12.9393, 79.1393),
    "Vellore Fort": (12.9206, 79.1295),
    "Chennai Airport": (12.9941, 80.1709),
    "Chennai Central": (13.0827, 80.2757),
    "Bengaluru Majestic": (12.9767, 77.5713),
    "Tirupati": (13.6288, 79.4192),
}
FIRST = ["Arun", "Divya", "Karthik", "Sneha", "Rahul", "Priya", "Vikram", "Ananya",
         "Harish", "Meera", "Rohit", "Lakshmi", "Sanjay", "Nisha", "Aditya", "Keerthana"]
LAST = ["R", "S", "K", "M", "P", "N", "V", "T"]
START = datetime(2027, 1, 8, 6, 0)


def km(a, b):
    (la1, lo1), (la2, lo2) = PLACES[a], PLACES[b]
    dlat, dlon = math.radians(la2 - la1), math.radians(lo2 - lo1)
    h = math.sin(dlat / 2) ** 2 + math.cos(math.radians(la1)) * math.cos(math.radians(la2)) * math.sin(dlon / 2) ** 2
    return round(2 * 6371 * math.asin(math.sqrt(h)) * 1.25, 1)  # 1.25 = rough road factor


def main():
    users = []
    for i in range(40):
        role = "driver" if i < 14 else "rider"
        users.append({
            "user_id": f"U{i + 1:03d}",
            "name": f"{random.choice(FIRST)} {random.choice(LAST)}",
            "role": role,
            "hostel_block": random.choice(["A", "B", "C", "D", "E", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q"]),
            "verified": "yes" if role == "rider" or random.random() < 0.85 else "pending",
            "rating": round(random.uniform(3.6, 5.0), 1),
        })
    drivers = [u for u in users if u["role"] == "driver" and u["verified"] == "yes"]
    riders = [u for u in users if u["role"] == "rider"]

    offers = []
    far = ["Chennai Airport", "Chennai Central", "Bengaluru Majestic", "Tirupati"]
    near = [p for p in PLACES if p not in far and p != "VIT Main Gate"]
    for i in range(30):
        dest = random.choice(far if random.random() < 0.5 else near)
        d = km("VIT Main Gate", dest)
        seats = random.choice([1, 2, 3, 3, 4])
        fuel_cost = round(d * random.uniform(6.5, 8.0))  # trip cost shared by everyone in the car
        offers.append({
            "offer_id": f"O{i + 1:03d}",
            "driver_id": random.choice(drivers)["user_id"],
            "origin": "VIT Main Gate",
            "destination": dest,
            "departure": (START + timedelta(hours=random.randint(0, 72), minutes=random.choice([0, 15, 30, 45]))).isoformat(timespec="minutes"),
            "distance_km": d,
            "seats_offered": seats,
            "vehicle": "car" if seats > 1 else random.choice(["car", "bike"]),
            "trip_cost_inr": fuel_cost,
        })

    requests = []
    for i in range(60):
        o = random.choice(offers)
        dep = datetime.fromisoformat(o["departure"]) + timedelta(minutes=random.choice([-45, -30, -15, 0, 15, 30, 60]))
        requests.append({
            "request_id": f"R{i + 1:03d}",
            "rider_id": random.choice(riders)["user_id"],
            "pickup": "VIT Main Gate",
            "drop": o["destination"],
            "wanted_departure": dep.isoformat(timespec="minutes"),
            "seats_needed": random.choice([1, 1, 1, 2]),
            "max_wait_min": random.choice([15, 30, 45, 60]),
        })

    for name, rows in [("users.csv", users), ("ride_offers.csv", offers), ("ride_requests.csv", requests)]:
        with open(name, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        print(f"wrote {name} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
