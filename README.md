# 🌾 Agri-Pulse Analytics: Agriculture & Agribusiness Data Visualization Suite

**Author:** Abdul Soleh  
**Role:** Virtual Junior Data Visualization Analyst (Gurgaon)  
**Domain:** Agriculture & Agribusiness Analytics  

## 📌 Project Overview
**Agri-Pulse Analytics** is an end-to-end agricultural intelligence and interactive visualization solution designed to connect upstream agronomic telemetry (crop acreage, yield, monsoon precipitation anomalies, and irrigation coverage) with downstream market and supply-chain operations (daily mandi arrivals, modal price volatility, MSP parity, and cold-storage capacity).

## 📂 Repository Structure
* **`week1_planning/kpi_and_source_config.py`**: Codifies public data repository schemas (MoAFW DES, Agmarknet, IMD, NHB), Government MSP benchmarks, and strategic domain KPIs.
* **`week2_etl_and_modeling/01_generate_agri_datasets.py`**: Generates multi-season synthetic datasets replicating Indian agricultural telemetry across districts and mandis.
* **`week2_etl_and_modeling/02_etl_lgd_harmonization.py`**: Implements a 5-stage ETL pipeline featuring Local Government Directory (LGD) spatial crosswalk resolution, unit standardization (Quintals to Metric Tonnes), IQR price-outlier filtering, and Star Schema export (`Dim_Geography`, `Fact_Crop_Production`, `Fact_Mandi_Transactions`).
* **`week3_interactive_dashboard/app_agri_pulse_dashboard.py`**: Interactive Streamlit & Plotly Command Center featuring synchronized global slicers, KPI summary cards, an agro-climatic yield/rainfall map, a dual-axis seasonal mandi price corridor chart, and a cold-storage bottleneck matrix.
* **`week4_evaluation_and_insights/04_evaluation_and_insights_audit.py`**: Automates query latency benchmarking and quantifies empirical agribusiness insights (rainfed yield gaps, harvest-glut price drops, and cold-storage deficits).

## 🚀 Quickstart Execution Guide

1. **Clone the Repository & Install Dependencies**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/agri-pulse-agribusiness-analytics.git
   cd agri-pulse-agribusiness-analytics
   pip install -r requirements.txt
