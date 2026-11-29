"""
Week 1: Strategic Planning & Agribusiness KPI Definitions
Project: Agri-Pulse Analytics (Agriculture & Agribusiness Visualization)
Author: Abdul Soleh
"""

PUBLIC_DATA_SOURCES = {
    "DES_Crop_Production": {
        "custodian": "Ministry of Agriculture & Farmers Welfare (MoAFW)",
        "granularity": "District-level, Seasonal (Kharif, Rabi, Zaid)",
        "key_columns": ["LGD_District_Code", "Crop_Year", "Season", "Crop", "Area_Ha", "Production_MT"]
    },
    "Agmarknet_Mandi_Prices": {
        "custodian": "Directorate of Marketing & Inspection (DMI)",
        "granularity": "Mandi-level, Daily",
        "key_columns": ["LGD_District_Code", "Mandi_Name", "Arrival_Date", "Commodity", "Arrival_MT", "Modal_Price_INR_Qtl"]
    },
    "IMD_Rainfall_Telemetry": {
        "custodian": "India Meteorological Department (IMD)",
        "granularity": "District-level, Weekly / Seasonal",
        "key_columns": ["LGD_District_Code", "Crop_Year", "Season", "Actual_Rain_mm", "Normal_Rain_mm"]
    },
    "NHB_Cold_Storage": {
        "custodian": "National Horticulture Board (NHB)",
        "granularity": "District-level, Annual",
        "key_columns": ["LGD_District_Code", "Facility_Count", "Cold_Storage_Capacity_MT"]
    }
}

# Government Minimum Support Price (MSP) Benchmarks (INR per Quintal)
MSP_BENCHMARKS_INR_QTL = {
    "Paddy": 2300.0,
    "Wheat": 2275.0,
    "Tur (Arhar)": 7550.0,
    "Soybean": 4892.0,
    "Maize": 2225.0,
    "Onion": 1600.0,   # Reference Market Intervention Floor
    "Potato": 1400.0   # Reference Market Intervention Floor
}

STRATEGIC_KPIS = [
    "Weighted Average Yield (kg/ha)",
    "Rainfall Departure (% from LPA)",
    "MSP Realization Ratio (Modal Price / MSP)",
    "30-Day Mandi Price Volatility Coefficient (CV%)",
    "Cold-Storage Capacity Utilization (%)"
]

if __name__ == "__main__":
    print("Agri-Pulse Week 1 Configuration Loaded Successfully.")
    print(f"Configured {len(PUBLIC_DATA_SOURCES)} public repositories and {len(STRATEGIC_KPIS)} core KPIs.")
