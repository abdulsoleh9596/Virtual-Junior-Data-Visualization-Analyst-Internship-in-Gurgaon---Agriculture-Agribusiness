"""
Week 2 (Part A): Reproducible Agribusiness Dataset Generator
Simulates MoAFW (DES), Agmarknet, IMD Rainfall, and NHB Cold Storage feeds.
"""

import os
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)
os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

DISTRICTS = [
    {"lgd": 101, "state": "Haryana", "district": "Gurugram", "zone": "Trans-Gangetic", "irrigated_pct": 0.88, "lat": 28.45, "lon": 77.02},
    {"lgd": 102, "state": "Haryana", "district": "Hisar", "zone": "Trans-Gangetic", "irrigated_pct": 0.84, "lat": 29.15, "lon": 75.72},
    {"lgd": 103, "state": "Punjab", "district": "Ludhiana", "zone": "Trans-Gangetic", "irrigated_pct": 0.98, "lat": 30.90, "lon": 75.85},
    {"lgd": 104, "state": "Maharashtra", "district": "Nashik", "zone": "Western Plateau", "irrigated_pct": 0.52, "lat": 19.99, "lon": 73.78},
    {"lgd": 105, "state": "Maharashtra", "district": "Latur", "zone": "Western Plateau", "irrigated_pct": 0.24, "lat": 18.40, "lon": 76.56},
    {"lgd": 106, "state": "Madhya Pradesh", "district": "Indore", "zone": "Central Plateau", "irrigated_pct": 0.61, "lat": 22.71, "lon": 75.85},
    {"lgd": 107, "state": "Uttar Pradesh", "district": "Agra", "zone": "Upper Gangetic", "irrigated_pct": 0.91, "lat": 27.17, "lon": 78.00},
    {"lgd": 108, "state": "Karnataka", "district": "Belagavi", "zone": "Southern Plateau", "irrigated_pct": 0.43, "lat": 15.84, "lon": 74.49},
]

CROPS = [
    {"crop": "Wheat", "season": "Rabi", "base_yield": 4200, "base_price": 2340, "perishable": False},
    {"crop": "Paddy", "season": "Kharif", "base_yield": 3900, "base_price": 2310, "perishable": False},
    {"crop": "Tur (Arhar)", "season": "Kharif", "base_yield": 1150, "base_price": 7400, "perishable": False},
    {"crop": "Soybean", "season": "Kharif", "base_yield": 1450, "base_price": 4750, "perishable": False},
    {"crop": "Onion", "season": "Rabi", "base_yield": 18500, "base_price": 1750, "perishable": True},
    {"crop": "Potato", "season": "Rabi", "base_yield": 24000, "base_price": 1480, "perishable": True},
]

# 1. Generate DES Crop Production & IMD Rainfall (2021-2026)
prod_rows, rain_rows = [], []
for year in range(2021, 2026):
    crop_year = f"{year}-{str(year+1)[-2:]}"
    for d in DISTRICTS:
        # Inject intentional spelling variants for Week 2 ETL cleaning demo
        raw_dist_name = "Gurgaon" if (d["district"] == "Gurugram" and year % 2 == 0) else (
            "Belgaum" if (d["district"] == "Belagavi" and year % 2 == 1) else d["district"]
        )
        for season in ["Kharif", "Rabi"]:
            normal_rain = 680.0 if season == "Kharif" else 110.0
            departure = np.random.uniform(-0.28, 0.22)
            actual_rain = round(normal_rain * (1 + departure), 1)
            rain_rows.append({
                "State": d["state"], "District": raw_dist_name, "Crop_Year": crop_year,
                "Season": season, "Actual_Rain_mm": actual_rain, "Normal_Rain_mm": normal_rain
            })

        for c in CROPS:
            area = round(np.random.uniform(18000, 95000), 1)
            rain_factor = 1.0 + (departure * (1 - d["irrigated_pct"]) * 0.85)
            yield_kgha = c["base_yield"] * (0.82 + 0.25 * d["irrigated_pct"]) * rain_factor * np.random.uniform(0.94, 1.06)
            production_mt = round((area * yield_kgha) / 1000.0, 2)
            prod_rows.append({
                "State": d["state"], "District": raw_dist_name, "Crop_Year": crop_year,
                "Season": c["season"], "Crop": c["crop"], "Area_Ha": area, "Production_MT": production_mt
            })

pd.DataFrame(prod_rows).to_csv("data/raw/des_crop_production_raw.csv", index=False)
pd.DataFrame(rain_rows).to_csv("data/raw/imd_rainfall_raw.csv", index=False)

# 2. Generate Agmarknet Daily Mandi Prices (365 days)
mandi_rows = []
start_dt = datetime(2025, 10, 1)
for day_offset in range(365):
    dt = start_dt + timedelta(days=day_offset)
    month = dt.month
    for d in DISTRICTS:
        for c in CROPS:
            # Simulate harvest glut during March-April (Rabi) and Oct-Nov (Kharif)
            is_glut = (c["season"] == "Rabi" and month in [3, 4]) or (c["season"] == "Kharif" and month in [10, 11])
            arrival_mt = round(np.random.uniform(180, 420) if is_glut else np.random.uniform(35, 120), 2)
            price_mult = np.random.uniform(0.72, 0.88) if is_glut else np.random.uniform(0.98, 1.22)
            modal_price = round(c["base_price"] * price_mult, 2)
            # Inject occasional unit mismatch & outlier
            unit = "Quintal" if np.random.rand() < 0.04 else "MT"
            if unit == "Quintal":
                arrival_mt *= 10.0
            mandi_rows.append({
                "Arrival_Date": dt.strftime("%Y-%m-%d"),
                "State": d["state"],
                "District": d["district"],
                "Mandi_Name": f"{d['district']} APMC Main",
                "Commodity": c["crop"],
                "Arrival_Qty": arrival_mt,
                "Unit": unit,
                "Min_Price": round(modal_price * 0.91, 2),
                "Modal_Price": modal_price,
                "Max_Price": round(modal_price * 1.09, 2)
            })

pd.DataFrame(mandi_rows).to_csv("data/raw/agmarknet_mandi_raw.csv", index=False)

# 3. Generate NHB Cold Storage Registry
cold_rows = []
for d in DISTRICTS:
    cap = np.random.randint(45000, 260000) if d["district"] in ["Agra", "Indore", "Ludhiana"] else np.random.randint(8000, 32000)
    cold_rows.append({
        "LGD_District_Code": d["lgd"], "State": d["state"], "District": d["district"],
        "Agro_Climatic_Zone": d["zone"], "Irrigated_Share": d["irrigated_pct"],
        "Latitude": d["lat"], "Longitude": d["lon"],
        "Cold_Storage_Facilities": np.random.randint(8, 65),
        "Cold_Storage_Capacity_MT": cap
    })

pd.DataFrame(cold_rows).to_csv("data/raw/nhb_cold_storage_raw.csv", index=False)
print("All 4 raw public agricultural datasets generated in data/raw/.")
