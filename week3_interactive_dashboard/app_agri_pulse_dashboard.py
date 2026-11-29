"""
Week 3: Interactive Agribusiness Command Center (Agri-Pulse Analytics)
Run via: streamlit run week3_interactive_dashboard/app_agri_pulse_dashboard.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title="Agri-Pulse Enterprise Analytics", layout="wide")

@st.cache_data
def load_star_schema():
    geo = pd.read_csv("data/processed/Dim_Geography.csv")
    prod = pd.read_csv("data/processed/Fact_Crop_Production.csv")
    mandi = pd.read_csv("data/processed/Fact_Mandi_Transactions.csv")
    mandi["Arrival_Date"] = pd.to_datetime(mandi["Arrival_Date"])
    return geo, prod, mandi

geo, prod, mandi = load_star_schema()

# Top Command Banner
st.markdown("## 🌾 AGRI-PULSE ENTERPRISE ANALYTICS | KHARIF & RABI COMMAND CENTER")
st.caption("Synchronized Star Schema Intelligence | Sources: MoAFW (DES), Agmarknet, IMD & NHB")

# Zone 2: Left-Rail Global Filter Panel
st.sidebar.header("Global Agribusiness Filters")
selected_year = st.sidebar.selectbox("Agrarian Crop Year", sorted(prod["Crop_Year"].unique(), reverse=True))
selected_season = st.sidebar.multiselect("Agricultural Season", ["Kharif", "Rabi"], default=["Kharif", "Rabi"])
selected_state = st.sidebar.multiselect("State", sorted(geo["State"].unique()), default=sorted(geo["State"].unique()))
selected_crop = st.sidebar.selectbox("Benchmark Commodity", sorted(prod["Crop"].unique()))

# Filter Datasets
geo_f = geo[geo["State"].isin(selected_state)]
lgd_ids = geo_f["LGD_District_Code"].unique()

prod_f = prod[
    (prod["Crop_Year"] == selected_year) &
    (prod["Season"].isin(selected_season)) &
    (prod["LGD_District_Code"].isin(lgd_ids)) &
    (prod["Crop"] == selected_crop)
].merge(geo_f, on=["LGD_District_Code", "State"], how="inner")

mandi_f = mandi[
    (mandi["LGD_District_Code"].isin(lgd_ids)) &
    (mandi["Commodity"] == selected_crop)
]

# Zone 3: Executive KPI Ribbon
k1, k2, k3, k4 = st.columns(4)
total_output_mmt = prod_f["Production_MT"].sum() / 1_000_000.0
weighted_yield = (prod_f["Production_MT"].sum() * 1000.0) / max(prod_f["Area_Ha"].sum(), 1)
avg_modal_price = mandi_f["Modal_Price"].mean()
msp_val = mandi_f["MSP_Benchmark"].iloc[0] if not mandi_f.empty else 0
msp_delta_pct = ((avg_modal_price - msp_val) / msp_val * 100.0) if msp_val else 0

perishable_prod = prod[(prod["Crop_Year"] == selected_year) & (prod["Crop"].isin(["Onion", "Potato"])) & (prod["LGD_District_Code"].isin(lgd_ids))]["Production_MT"].sum()
storage_util = min((perishable_prod / max(geo_f["Cold_Storage_Capacity_MT"].sum(), 1)) * 100.0, 145.0)

k1.metric("Total Crop Output", f"{total_output_mmt:.3f} MMT", "Active Selection")
k2.metric("Weighted Avg Yield", f"{weighted_yield:,.0f} kg/ha", f"{selected_crop}")
k3.metric("Benchmark Modal Price", f"₹{avg_modal_price:,.0f} / Qtl", f"{msp_delta_pct:+.1f}% vs MSP")
k4.metric("Cold-Storage Utilization", f"{storage_util:.1f}%", "Perishable Load")

st.divider()

# Zone 4: Primary Analytical Workspace
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("1. Agro-Climatic Yield & Rainfall Anomaly Atlas")
    if not prod_f.empty:
        fig_map = px.scatter_mapbox(
            prod_f,
            lat="Latitude",
            lon="Longitude",
            size="Production_MT",
            color="Yield_Kg_Ha",
            hover_name="District",
            hover_data={"Rainfall_Departure_Pct": True, "Irrigated_Share": ":.0%", "Production_MT": ":,.0f"},
            color_continuous_scale="YlGn",
            size_max=28,
            zoom=4.2,
            mapbox_style="carto-positron"
        )
        fig_map.update_layout(margin=dict(l=0, r=0, t=10, b=0), height=380)
        st.plotly_chart(fig_map, use_container_width=True)

with col_right:
    st.subheader("2. Seasonal Mandi Arrivals vs. Modal Price & MSP")
    if not mandi_f.empty:
        weekly = mandi_f.resample("W", on="Arrival_Date").agg({
            "Arrival_MT": "sum",
            "Modal_Price": "mean",
            "MSP_Benchmark": "mean"
        }).reset_index()

        fig_combo = make_subplots(specs=[[{"secondary_y": True}]])
        fig_combo.add_trace(
            go.Bar(x=weekly["Arrival_Date"], y=weekly["Arrival_MT"], name="Weekly Arrivals (MT)", marker_color="#cbd5e1"),
            secondary_y=False
        )
        fig_combo.add_trace(
            go.Scatter(x=weekly["Arrival_Date"], y=weekly["Modal_Price"], name="Modal Price (INR/Qtl)", line=dict(color="#15803d", width=2.5)),
            secondary_y=True
        )
        fig_combo.add_trace(
            go.Scatter(x=weekly["Arrival_Date"], y=weekly["MSP_Benchmark"], name="MSP Benchmark", line=dict(color="#dc2626", dash="dash", width=2)),
            secondary_y=True
        )
        fig_combo.update_layout(height=380, margin=dict(l=10, r=10, t=10, b=10), legend=dict(orientation="h", y=1.12))
        st.plotly_chart(fig_combo, use_container_width=True)

# Lower Panel: Supply Chain & Cold-Storage Bottleneck Matrix
st.subheader("3. Supply Chain & Cold-Storage Bottleneck Matrix")
perish_summary = prod[(prod["Crop_Year"] == selected_year) & (prod["Crop"].isin(["Onion", "Potato"]))].groupby("LGD_District_Code")["Production_MT"].sum().reset_index()
bottleneck_df = geo_f.merge(perish_summary, on="LGD_District_Code", how="left").fillna({"Production_MT": 0})
bottleneck_df["Storage_Deficit_MT"] = np.maximum(bottleneck_df["Production_MT"] - bottleneck_df["Cold_Storage_Capacity_MT"], 0)
bottleneck_df["Utilization_Pct"] = np.round((bottleneck_df["Production_MT"] / bottleneck_df["Cold_Storage_Capacity_MT"]) * 100.0, 1)

st.dataframe(
    bottleneck_df[["State", "District", "Agro_Climatic_Zone", "Production_MT", "Cold_Storage_Capacity_MT", "Storage_Deficit_MT", "Utilization_Pct"]]
    .sort_values("Storage_Deficit_MT", ascending=False),
    use_container_width=True
)
