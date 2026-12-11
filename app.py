import re
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "dataset" / "skillwallet_crop_cleaned.xlsx"
SUSPICIOUS_PRODUCTION_VALUE = 958283.529897

st.set_page_config(
    page_title="India Agriculture Analytics",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.stApp { background-color: #f5f8f5; color: #24352a; }
h1, h2, h3 { color: #174d32 !important; font-weight: 750; }
p, label { color: #344b3a; }
section[data-testid="stSidebar"] { background-color: #e8f1e9; }
section[data-testid="stSidebar"] * { color: #243b2b; }
div[data-testid="stMetric"] {
    background-color: #ffffff !important; border: 1px solid #d5e5d8;
    padding: 18px; border-radius: 14px; box-shadow: 0 3px 10px rgba(0,0,0,0.06);
}
div[data-testid="stMetricLabel"] { color: #526b59 !important; }
div[data-testid="stMetricValue"] { color: #176b3a !important; font-weight: bold; }
.project-subtitle { color: #52745c !important; font-size: 18px; }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found at {DATA_PATH}. Keep the Excel file inside the dataset folder."
        )
    data = pd.read_excel(DATA_PATH)
    required = [
        "State_Name", "District_Name", "Crop", "Crop_Year", "Season",
        "Area", "Production", "Production_Units", "Yield"
    ]
    missing = [col for col in required if col not in data.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")

    for col in ["Area", "Production", "Yield", "Crop_Year_Numeric"]:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce")

    if "Crop_Year_Numeric" not in data.columns:
        data["Crop_Year_Numeric"] = pd.to_numeric(
            data["Crop_Year"].astype(str).str.extract(r"(\d{4})")[0],
            errors="coerce"
        )

    data["Suspicious_Record"] = data["Production"].apply(
        lambda x: pd.notna(x) and abs(float(x) - SUSPICIOUS_PRODUCTION_VALUE) <= 0.00001
    )
    data = data.dropna(subset=[
        "State_Name", "Crop", "Season", "Crop_Year_Numeric",
        "Area", "Production", "Production_Units"
    ]).copy()
    return data


try:
    df = load_data()
except Exception as exc:
    st.error(f"Unable to load dataset: {exc}")
    st.stop()

min_year = int(df["Crop_Year_Numeric"].min())
max_year = int(df["Crop_Year_Numeric"].max())
unit_values = sorted(df["Production_Units"].dropna().astype(str).unique().tolist())

st.title("🌾 India's Agricultural Crop Production Analysis")
st.markdown(
    f'<p class="project-subtitle">Interactive Agricultural Analytics Dashboard | {min_year}–{max_year}</p>',
    unsafe_allow_html=True
)
st.markdown("---")

st.sidebar.title("🌱 Dashboard Controls")
st.sidebar.markdown("### Data Filters")
selected_years = st.sidebar.slider(
    "Select Year Range", min_value=min_year, max_value=max_year,
    value=(min_year, max_year), step=1
)
all_states = sorted(df["State_Name"].dropna().unique().tolist())
selected_states = st.sidebar.multiselect("Select States", all_states, default=all_states)
all_crops = sorted(df["Crop"].dropna().unique().tolist())
selected_crops = st.sidebar.multiselect("Select Crops", all_crops, default=all_crops)
all_seasons = sorted(df["Season"].dropna().unique().tolist())
selected_seasons = st.sidebar.multiselect("Select Seasons", all_seasons, default=all_seasons)

selected_unit = st.sidebar.selectbox(
    "Production unit (required for comparable totals)", unit_values,
    help="Production values in Tonnes, Bales and Nuts are not added together."
)
exclude_suspicious = st.sidebar.checkbox(
    "Exclude flagged repeated-value records from analysis", value=True,
    help="4,961 records share the same unusual production value. They are flagged for review, not proven errors."
)
page = st.sidebar.radio(
    "📊 Select Dashboard",
    ["National Overview", "Farmer's View", "Policy Analyst's View", "Investor's View"]
)

filtered_all = df[
    df["Crop_Year_Numeric"].between(*selected_years)
    & df["State_Name"].isin(selected_states)
    & df["Crop"].isin(selected_crops)
    & df["Season"].isin(selected_seasons)
    & df["Production_Units"].astype(str).eq(selected_unit)
].copy()

flagged_in_selection = int(filtered_all["Suspicious_Record"].sum())
filtered = filtered_all.loc[~filtered_all["Suspicious_Record"]].copy() if exclude_suspicious else filtered_all.copy()

if filtered.empty:
    st.warning("No records found for these filters. Please change your selections.")
    st.stop()

st.sidebar.caption(f"Flagged records in current selection: {flagged_in_selection:,}")
st.sidebar.caption(f"Records used in analysis: {len(filtered):,}")

csv_data = filtered.to_csv(index=False).encode("utf-8")
st.sidebar.download_button(
    "📥 Download Filtered Data", data=csv_data,
    file_name="india_agriculture_filtered.csv", mime="text/csv"
)

# Selected production unit ensures every production total in this dashboard is unit-consistent.
total_records = len(filtered)
total_states = filtered["State_Name"].nunique()
total_crops = filtered["Crop"].nunique()
mean_yield = filtered["Yield"].mean()
total_area = filtered["Area"].sum()
total_production = filtered["Production"].sum()

def style_chart(fig, height=420):
    fig.update_layout(
        height=height, template="plotly_white",
        font=dict(family="Arial", size=12, color="#263b2c"),
        title_font=dict(size=18, color="#174d32"),
        margin=dict(l=35, r=35, t=65, b=45),
        hoverlabel=dict(bgcolor="white", font_size=13),
    )
    return fig

def show_kpis():
    st.subheader("📌 Agricultural Performance Indicators")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Records Analyzed", f"{total_records:,}")
    c2.metric("States / UTs", f"{total_states}")
    c3.metric("Crop Types", f"{total_crops}")
    c4.metric("Mean Recorded Yield", f"{mean_yield:,.2f}" if pd.notna(mean_yield) else "N/A")
    st.caption(
        f"Selected production unit: {selected_unit} | "
        f"Recorded area total: {total_area:,.2f} hectares | "
        f"Production total: {total_production:,.2f} {selected_unit}"
    )
    st.caption(
        "Yield is an arithmetic mean of recorded crop-level yields; compare within the same crop "
        "and production unit for meaningful interpretation."
    )
    if flagged_in_selection:
        st.warning(
            f"{flagged_in_selection:,} suspicious repeated-value records occur in the current selection. "
            + ("They are excluded from these calculations." if exclude_suspicious else
               "They are included because the exclusion option is off.")
        )

def production_by(group_col):
    return (filtered.groupby(group_col, dropna=False)["Production"]
            .sum().reset_index().sort_values("Production", ascending=False))

if page == "National Overview":
    st.header("🇮🇳 National Agricultural Overview")
    show_kpis()
    st.markdown("---")
    left, right = st.columns(2)
    with left:
        crop_data = production_by("Crop").head(10).sort_values("Production")
        fig = px.bar(crop_data, x="Production", y="Crop", orientation="h",
                     title=f"Top 10 Crops by Production ({selected_unit})",
                     color="Production", color_continuous_scale="Greens")
        st.plotly_chart(style_chart(fig), use_container_width=True)
    with right:
        yearly = filtered.groupby("Crop_Year_Numeric")["Production"].sum().reset_index()
        yearly = yearly.sort_values("Crop_Year_Numeric")
        fig = px.line(yearly, x="Crop_Year_Numeric", y="Production", markers=True,
                      title=f"Year-wise Production Trend ({selected_unit})")
        fig.update_traces(line=dict(width=3), marker=dict(size=7))
        st.plotly_chart(style_chart(fig), use_container_width=True)

    left, right = st.columns(2)
    with left:
        season_data = production_by("Season")
        fig = px.pie(season_data, names="Season", values="Production", hole=0.45,
                     title=f"Season-wise Production ({selected_unit})")
        st.plotly_chart(style_chart(fig), use_container_width=True)
    with right:
        state_data = production_by("State_Name").head(10).sort_values("Production")
        fig = px.bar(state_data, x="Production", y="State_Name", orientation="h",
                     title=f"Leading States by Production ({selected_unit})",
                     color="Production", color_continuous_scale="Teal")
        st.plotly_chart(style_chart(fig), use_container_width=True)

    st.subheader("🗺️ State-wise Agricultural Production Map")
    try:
        import requests
        geojson_url = "https://raw.githubusercontent.com/geohacker/india/master/state/india_state.geojson"
        response = requests.get(geojson_url, timeout=30)
        response.raise_for_status()
        geojson = response.json()
        features = geojson.get("features", [])
        if not features:
            raise ValueError("GeoJSON contains no features.")
        keys = ["NAME_1", "name_1", "NAME", "name", "ST_NM", "state", "State", "STATE_NAME", "state_name"]
        props = features[0].get("properties", {})
        key = next((k for k in keys if k in props), None)
        if key is None:
            raise ValueError(f"Could not identify state-name property. Available: {list(props)}")
        def norm(value):
            return re.sub(r"[^a-z0-9]", "", str(value).lower())
        aliases = {
            "odisha": "orissa", "orissa": "odisha",
            "andamanandnicobarislands": "andamanandnicobar",
            "andamanandnicobar": "andamanandnicobarislands",
            "uttarakhand": "uttaranchal", "uttaranchal": "uttarakhand",
            "jammukashmir": "jammuandkashmir",
        }
        geo_names = [f.get("properties", {}).get(key) for f in features]
        lookup = {norm(n): n for n in geo_names if n is not None}
        map_data = production_by("State_Name")
        def match_name(name):
            k = norm(name)
            if k in lookup:
                return lookup[k]
            alias = aliases.get(k)
            return lookup.get(alias) if alias else None
        map_data["Map_State"] = map_data["State_Name"].apply(match_name)
        matched = map_data.dropna(subset=["Map_State"])
        if matched.empty:
            raise ValueError("No dataset state names matched the GeoJSON.")
        fig = px.choropleth(
            matched, geojson=geojson, locations="Map_State",
            featureidkey=f"properties.{key}", color="Production",
            hover_name="State_Name", hover_data={"Production": ":,.2f", "Map_State": False},
            color_continuous_scale="Greens",
            title=f"Production Across Indian States ({selected_unit})"
        )
        fig.update_geos(fitbounds="locations", visible=False)
        fig.update_layout(height=600, margin=dict(l=0, r=0, t=60, b=0))
        st.plotly_chart(style_chart(fig, 600), use_container_width=True)
        unmatched = map_data[map_data["Map_State"].isna()]["State_Name"].tolist()
        if unmatched:
            st.caption("States not represented on this map source: " + ", ".join(unmatched))
    except Exception as exc:
        st.info("The map needs an internet connection to retrieve its GeoJSON boundary file.")
        st.caption(f"Map diagnostic: {exc}")

elif page == "Farmer's View":
    st.header("👨‍🌾 Farmer's Dashboard")
    st.info("Explore historical crop yield and seasonal performance to support regional farming decisions.")
    show_kpis()
    st.markdown("---")
    left, right = st.columns(2)
    with left:
        crop_yield = (filtered.groupby("Crop")["Yield"].mean().nlargest(10)
                      .reset_index().sort_values("Yield"))
        fig = px.bar(crop_yield, x="Yield", y="Crop", orientation="h",
                     title="Top 10 Crops by Mean Recorded Yield",
                     color="Yield", color_continuous_scale="Greens")
        st.plotly_chart(style_chart(fig), use_container_width=True)
    with right:
        seasonal = production_by("Season")
        fig = px.bar(seasonal, x="Season", y="Production",
                     title=f"Production by Growing Season ({selected_unit})",
                     color="Production", color_continuous_scale="Teal")
        st.plotly_chart(style_chart(fig), use_container_width=True)

    st.subheader("🔎 Individual Crop Analysis")
    selected_crop = st.selectbox("Choose a crop", sorted(filtered["Crop"].unique()))
    crop_filtered = filtered[filtered["Crop"] == selected_crop]
    crop_yearly = crop_filtered.groupby("Crop_Year_Numeric")["Yield"].mean().reset_index()
    crop_yearly = crop_yearly.sort_values("Crop_Year_Numeric")
    fig = px.line(crop_yearly, x="Crop_Year_Numeric", y="Yield", markers=True,
                  title=f"{selected_crop} - Historical Yield Trend")
    st.plotly_chart(style_chart(fig), use_container_width=True)

    st.subheader("Crop Performance Details")
    crop_details = (filtered.groupby("Crop")
                    .agg(Mean_Yield=("Yield", "mean"),
                         Total_Area_Hectares=("Area", "sum"),
                         Production=("Production", "sum"))
                    .reset_index().sort_values("Mean_Yield", ascending=False))
    st.dataframe(crop_details, use_container_width=True, hide_index=True)

elif page == "Policy Analyst's View":
    st.header("🏛️ Government Policy Analyst Dashboard")
    st.info("Compare regional agricultural productivity, examine historical trends and identify areas for further investigation.")
    show_kpis()
    st.markdown("---")
    state_data = (filtered.groupby("State_Name")
                  .agg(Production=("Production", "sum"),
                       Mean_Yield=("Yield", "mean"),
                       Cultivated_Area_Hectares=("Area", "sum"))
                  .reset_index())
    left, right = st.columns(2)
    with left:
        leading = state_data.nlargest(10, "Production")
        fig = px.bar(leading, x="Production", y="State_Name", orientation="h",
                     title=f"Top 10 States by Production ({selected_unit})",
                     color="Production", color_continuous_scale="Greens")
        st.plotly_chart(style_chart(fig), use_container_width=True)
    with right:
        low_yield = state_data.nsmallest(10, "Mean_Yield")
        fig = px.bar(low_yield, x="Mean_Yield", y="State_Name", orientation="h",
                     title="10 States with Lowest Mean Recorded Yield",
                     color="Mean_Yield", color_continuous_scale="Oranges")
        st.plotly_chart(style_chart(fig), use_container_width=True)
    st.subheader("State-wise Cultivated Area Comparison")
    area_data = state_data.sort_values("Cultivated_Area_Hectares", ascending=False).head(15)
    fig = px.bar(area_data, x="State_Name", y="Cultivated_Area_Hectares",
                 title="Top 15 States by Recorded Cultivated Area",
                 color="Cultivated_Area_Hectares", color_continuous_scale="Teal")
    st.plotly_chart(style_chart(fig), use_container_width=True)
    st.subheader("State Performance Table")
    st.dataframe(state_data.sort_values("Mean_Yield"), use_container_width=True, hide_index=True)

elif page == "Investor's View":
    st.header("💼 Agribusiness Investor Dashboard")
    st.info("Explore historical production trends, crop performance and regional production patterns for investment research.")
    show_kpis()
    st.markdown("---")
    left, right = st.columns(2)
    with left:
        crop_data = production_by("Crop").head(10)
        fig = px.bar(crop_data, x="Crop", y="Production",
                     title=f"Leading Crops by Production ({selected_unit})",
                     color="Production", color_continuous_scale="Greens")
        st.plotly_chart(style_chart(fig), use_container_width=True)
    with right:
        state_data = production_by("State_Name").head(10).sort_values("Production")
        fig = px.bar(state_data, x="Production", y="State_Name", orientation="h",
                     title=f"Leading States ({selected_unit})",
                     color="Production", color_continuous_scale="Teal")
        st.plotly_chart(style_chart(fig), use_container_width=True)

    yearly = filtered.groupby("Crop_Year_Numeric")["Production"].sum().reset_index()
    yearly = yearly.sort_values("Crop_Year_Numeric")
    fig = px.line(yearly, x="Crop_Year_Numeric", y="Production", markers=True,
                  title=f"Historical Production Trend ({selected_unit})")
    st.plotly_chart(style_chart(fig), use_container_width=True)

    st.subheader("Year-on-Year Production Change")
    yearly["Growth_Percentage"] = yearly["Production"].pct_change() * 100
    growth_data = yearly.dropna(subset=["Growth_Percentage"])
    fig = px.bar(growth_data, x="Crop_Year_Numeric", y="Growth_Percentage",
                 title="Year-wise Production Change (%)",
                 color="Growth_Percentage", color_continuous_scale="RdYlGn")
    st.plotly_chart(style_chart(fig), use_container_width=True)
    st.caption("Historical changes are descriptive, not forecasts or guaranteed investment returns.")

st.markdown("---")
st.markdown(
    f"""<div style="text-align:center;color:#64776a;padding:15px;">
    <b>India's Agricultural Crop Production Analysis</b><br>
    Data Analytics Project | Historical Data {min_year}–{max_year}<br>
    Developed using Python, Pandas, Plotly and Streamlit
    </div>""",
    unsafe_allow_html=True
)
