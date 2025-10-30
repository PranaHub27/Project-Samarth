# app.py
# Streamlit prototype for Project Samarth - fixed for safe formatting
# Copy-paste and run directly.

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import re

st.set_page_config(page_title="Project Samarth - Q&A", layout="wide")

# ---------- DATA PATHS ----------
RAIN_CSV = "data/rainfall_area-wt_sd_1901-2015.csv"
CROP_CSV = "data/District_Wise_Area_Production_Yield_Value_Spice_Crops.csv"
RAIN_SOURCE = "IMD — Area-weighted rainfall (data.gov.in)"
CROP_SOURCE = "Spice crop dataset (uploaded by user) - District wise (CSV)"

# ---------- Load datasets ----------
@st.cache_data
def load_rainfall(path=RAIN_CSV):
    try:
        df = pd.read_csv(path, low_memory=False)
    except Exception as e:
        st.error(f"Could not load rainfall CSV at {path}: {e}")
        return None
    df.columns = [c.strip() for c in df.columns]
    possible_year_cols = [c for c in df.columns if 'year' in c.lower()]
    if possible_year_cols:
        ycol = possible_year_cols[0]
        df[ycol] = pd.to_numeric(df[ycol], errors='coerce').astype('Int64')
    return df

@st.cache_data
def load_crop(path=CROP_CSV):
    try:
        df = pd.read_csv(path, low_memory=False)
    except Exception as e:
        st.error(f"Could not load crop CSV at {path}: {e}")
        return None
    df.columns = [c for c in df.columns]
    return df

rain_df = load_rainfall()
crop_df = load_crop()

# ---------- Visuals ----------
st.title("🌾 Project Samarth — Intelligent Agriculture Q&A Prototype")
st.markdown("**Visual summary:** top spice-producing districts and rainfall trends.")
st.write(f"- Rainfall: {RAIN_SOURCE}")
st.write(f"- Crop data: {CROP_SOURCE}")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Top districts by Production (crop CSV)")
    if crop_df is not None:
        prod_col = next((c for c in crop_df.columns if 'production' in c.lower()), None)
        district_col = next((c for c in crop_df.columns if 'district' in c.lower()), None)
        if prod_col and district_col:
            agg = crop_df.groupby(district_col)[prod_col].sum().sort_values(ascending=False).head(10)
            fig, ax = plt.subplots(figsize=(6, 4))
            agg.plot(kind='barh', ax=ax)
            ax.invert_yaxis()
            ax.set_xlabel("Production")
            ax.set_title("Top 10 Districts by Production")
            st.pyplot(fig)
        else:
            st.warning("Crop CSV missing 'Production' or 'District' columns.")
    else:
        st.warning("Crop dataset not loaded.")

with col2:
    st.subheader("Rainfall: Annual trend sample (Telangana & Coastal Andhra)")
    if rain_df is not None:
        year_col = next((c for c in rain_df.columns if 'year' in c.lower()), None)
        annual_col = next((c for c in rain_df.columns if 'annual' in c.lower()), None)
        if year_col and annual_col and 'SUBDIVISION' in rain_df.columns:
            def safe_match(substring):
                return rain_df[rain_df['SUBDIVISION'].str.lower().str.contains(substring, na=False)]
            tel = safe_match('telangana')
            andhra = safe_match('andhra')
            fig2, ax2 = plt.subplots(figsize=(6, 4))
            if not tel.empty:
                tel.groupby(year_col)[annual_col].mean().plot(ax=ax2, label='Telangana')
            if not andhra.empty:
                andhra.groupby(year_col)[annual_col].mean().plot(ax=ax2, label='Coastal Andhra')
            ax2.set_xlabel("Year")
            ax2.set_ylabel("Annual Rainfall (mm)")
            ax2.legend()
            st.pyplot(fig2)
        else:
            st.warning("Rainfall CSV missing YEAR/ANNUAL/SUBDIVISION columns.")
    else:
        st.warning("Rainfall dataset not loaded.")

st.markdown("---")

# ---------- Q&A Section ----------
st.header("Ask a question (free text)")
st.write("Examples: `top crops`")
query = st.text_input("Type your question and press Enter")

# ---------- Helpers ----------
def extract_years(q):
    yrs = re.findall(r"(19|20)\d{2}", q)
    yrs = [int(y) for y in yrs]
    return (min(yrs), max(yrs)) if len(yrs) >= 2 else (None, None)

def handle_rainfall_query(q):
    start, end = extract_years(q)
    regions = [r for r in ['telangana', 'andhra', 'karnataka', 'maharashtra', 'kerala'] if r in q.lower()]
    if not regions:
        st.warning("No region detected. Mention states like Telangana, Andhra Pradesh, etc.")
        return
    year_col = next((c for c in rain_df.columns if 'year' in c.lower()), None)
    annual_col = next((c for c in rain_df.columns if 'annual' in c.lower()), None)
    st.subheader("Rainfall answer")
    for region in regions:
        subset = rain_df[rain_df['SUBDIVISION'].str.lower().str.contains(region, na=False)]
        if subset.empty:
            st.write(f"- {region.title()}: No data found.")
            continue
        if start and end:
            subset = subset[(subset[year_col] >= start) & (subset[year_col] <= end)]
        avg = subset[annual_col].dropna().astype(float).mean()
        if pd.isna(avg):
            st.write(f"- {region.title()}: No rainfall data available for this period.")
        else:
            st.write(f"- **{region.title()}** — avg annual rainfall: **{avg:.1f} mm** ({len(subset)} records)")
    st.caption(f"Data: {RAIN_CSV}")

def handle_crop_query(q):
    st.subheader("Crop production answer")
    if crop_df is None:
        st.error("Crop data not loaded.")
        return
    district_col = next((c for c in crop_df.columns if 'district' in c.lower()), None)
    prod_col = next((c for c in crop_df.columns if 'production' in c.lower()), None)
    if not (district_col and prod_col):
        st.error("Crop dataset missing district/production columns.")
        return
    top = crop_df.groupby(district_col)[prod_col].sum().reset_index().sort_values(by=prod_col, ascending=False)
    st.dataframe(top.head(10))
    st.caption(f"Data: {CROP_CSV}")

def handle_general(q):
    q_low = q.lower()
    if any(k in q_low for k in ['rain', 'monsoon', 'precip']):
        handle_rainfall_query(q)
    elif any(k in q_low for k in ['crop', 'production', 'yield', 'spice']):
        handle_crop_query(q)
    else:
        st.info("Try: 'Compare rainfall in Telangana and Andhra Pradesh from 2000 to 2010' or 'Show top districts by production'.")

if query.strip():
    try:
        handle_general(query)
    except Exception as e:
        st.error(f"An error occurred while answering: {e}")
else:
    st.write("Type a question above and press Enter.")
