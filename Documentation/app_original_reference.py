
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="India Agriculture Analytics",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "dataset" / "skillwallet_crop_cleaned.xlsx"


# =====================================================
# 2. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #f5f8f5;
    color: #24352a;
}

h1, h2, h3 {
    color: #174d32 !important;
    font-weight: 750;
}

p, label {
    color: #344b3a;
}

section[data-testid="stSidebar"] {
    background-color: #e8f1e9;
}

section[data-testid="stSidebar"] * {
    color: #243b2b;
}

div[data-testid="stMetric"] {
    background-color: #ffffff !important;
    border: 1px solid #d5e5d8;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 3px 10px rgba(0,0,0,0.06);
}

div[data-testid="stMetricLabel"] {
    color: #526b59 !important;
}

div[data-testid="stMetricValue"] {
    color: #176b3a !important;
    font-weight: bold;
}

.project-subtitle {
    color: #52745c !important;
    font-size: 18px;
}

div[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. LOAD DATASET
# =====================================================

@st.cache_data
def load_data():

    df = pd.read_excel(DATA_PATH)

    numeric_columns = [
        "Area",
        "Production",
        "Production_Normalized",
        "Yield",
        "Crop_Year_Numeric"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    df = df.dropna(
        subset=[
            "State_Name",
            "Crop",
            "Season",
            "Crop_Year_Numeric",
            "Production_Normalized"
        ]
    )

    return df


try:
    df = load_data()

except Exception as e:
    st.error(f"Unable to load dataset: {e}")
    st.stop()


# =====================================================
# 4. HEADER
# =====================================================

min_year = int(df["Crop_Year_Numeric"].min())
max_year = int(df["Crop_Year_Numeric"].max())

st.title("🌾 India's Agricultural Crop Production Analysis")

st.markdown(
    f'<p class="project-subtitle">'
    f'Interactive Agricultural Analytics Dashboard | '
    f'{min_year}–{max_year}'
    f'</p>',
    unsafe_allow_html=True
)

st.markdown("---")


# =====================================================
# 5. SIDEBAR FILTERS
# =====================================================

st.sidebar.title("🌱 Dashboard Controls")

st.sidebar.markdown("### Data Filters")

selected_years = st.sidebar.slider(
    "Select Year Range",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year),
    step=1
)

states = sorted(
    df["State_Name"].dropna().unique()
)

selected_states = st.sidebar.multiselect(
    "Select States",
    states,
    default=states
)

crops = sorted(
    df["Crop"].dropna().unique()
)

selected_crops = st.sidebar.multiselect(
    "Select Crops",
    crops,
    default=crops
)

seasons = sorted(
    df["Season"].dropna().unique()
)

selected_seasons = st.sidebar.multiselect(
    "Select Seasons",
    seasons,
    default=seasons
)

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "📊 Select Dashboard",
    [
        "National Overview",
        "Farmer's View",
        "Policy Analyst's View",
        "Investor's View"
    ]
)


# =====================================================
# 6. FILTER DATA
# =====================================================

filtered = df[
    df["Crop_Year_Numeric"].between(*selected_years)
    & df["State_Name"].isin(selected_states)
    & df["Crop"].isin(selected_crops)
    & df["Season"].isin(selected_seasons)
].copy()

if filtered.empty:

    st.warning(
        "No records found. Please change your dashboard filters."
    )

    st.stop()


# =====================================================
# 7. DOWNLOAD FILTERED DATA
# =====================================================

csv_data = filtered.to_csv(
    index=False
).encode("utf-8")

st.sidebar.download_button(
    label="📥 Download Filtered Data",
    data=csv_data,
    file_name="india_agriculture_filtered.csv",
    mime="text/csv"
)


# =====================================================
# 8. KPI CALCULATIONS
# =====================================================

total_records = len(filtered)

total_states = filtered["State_Name"].nunique()

total_crops = filtered["Crop"].nunique()

average_yield = filtered["Yield"].mean()

total_area = filtered["Area"].sum()

total_production = filtered[
    "Production_Normalized"
].sum()


# =====================================================
# 9. REUSABLE CHART SETTINGS
# =====================================================

def style_chart(fig, height=420):

    fig.update_layout(
        height=height,
        template="plotly_white",

        font=dict(
            family="Arial",
            size=12,
            color="#263b2c"
        ),

        title_font=dict(
            size=18,
            color="#174d32"
        ),

        margin=dict(
            l=35,
            r=35,
            t=65,
            b=45
        ),

        hoverlabel=dict(
            bgcolor="white",
            font_size=13
        )
    )

    return fig


# =====================================================
# 10. KPI CARDS
# =====================================================

def show_kpis():

    st.subheader(
        "📌 Agricultural Performance Indicators"
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Records",
        f"{total_records:,}"
    )

    c2.metric(
        "States / UTs",
        f"{total_states}"
    )

    c3.metric(
        "Crop Types",
        f"{total_crops}"
    )

    c4.metric(
        "Average Yield",
        f"{average_yield:,.2f}"
        if pd.notna(average_yield)
        else "N/A"
    )

    st.caption(
        f"Filtered cultivated area: {total_area:,.2f} | "
        f"Normalized production total: {total_production:,.2f}"
    )


# =====================================================
# 11. NATIONAL OVERVIEW DASHBOARD
# =====================================================

if page == "National Overview":

    st.header(
        "🇮🇳 National Agricultural Overview"
    )

    show_kpis()

    st.markdown("---")

    left, right = st.columns(2)

    # TOP 10 CROPS

    with left:

        crop_data = (
            filtered.groupby("Crop")[
                "Production_Normalized"
            ]
            .sum()
            .nlargest(10)
            .reset_index()
            .sort_values("Production_Normalized")
        )

        fig = px.bar(
            crop_data,
            x="Production_Normalized",
            y="Crop",
            orientation="h",
            title="Top 10 Crops by Normalized Production",
            color="Production_Normalized",
            color_continuous_scale="Greens"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # YEAR-WISE PRODUCTION TREND

    with right:

        yearly = (
            filtered.groupby("Crop_Year_Numeric")[
                "Production_Normalized"
            ]
            .sum()
            .reset_index()
            .sort_values("Crop_Year_Numeric")
        )

        fig = px.line(
            yearly,
            x="Crop_Year_Numeric",
            y="Production_Normalized",
            markers=True,
            title="Year-wise Agricultural Production Trend"
        )

        fig.update_traces(
            line=dict(width=3),
            marker=dict(size=7)
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    left, right = st.columns(2)

    # SEASON-WISE PRODUCTION

    with left:

        season_data = (
            filtered.groupby("Season")[
                "Production_Normalized"
            ]
            .sum()
            .reset_index()
        )

        fig = px.pie(
            season_data,
            names="Season",
            values="Production_Normalized",
            hole=0.45,
            title="Season-wise Production Distribution"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # STATE-WISE PRODUCTION

    with right:

        state_data = (
            filtered.groupby("State_Name")[
                "Production_Normalized"
            ]
            .sum()
            .nlargest(10)
            .reset_index()
        )

        fig = px.bar(
            state_data,
            x="State_Name",
            y="Production_Normalized",
            title="Leading States by Production",
            color="Production_Normalized",
            color_continuous_scale="Teal"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # STATE-WISE MAP
    st.subheader("🗺️ State-wise Agricultural Production Map")

    import requests
    import re

    map_data = (
        filtered.groupby("State_Name")["Production_Normalized"]
        .sum()
        .reset_index()
    )

    # Convert names to a comparable format so small spelling/spacing
    # differences between the Excel file and GeoJSON do not break matching.
    def normalize_state_name(value):
        return re.sub(r"[^a-z0-9]", "", str(value).lower())

    # A few common alternative spellings used by geographic datasets.
    state_aliases = {
        "odisha": "orissa",
        "orissa": "odisha",
        "andamanandnicobarislands": "andamanandnicobar",
        "andamanandnicobar": "andamanandnicobarislands",
        "uttarakhand": "uttaranchal",
        "uttaranchal": "uttarakhand",
        "jammukashmir": "jammuandkashmir",
    }

    try:
        geojson_url = (
            "https://raw.githubusercontent.com/"
            "geohacker/india/master/state/india_state.geojson"
        )
        response = requests.get(geojson_url, timeout=60)
        response.raise_for_status()
        india_geojson = response.json()

        features = india_geojson.get("features", [])
        if not features:
            raise ValueError("The GeoJSON file contains no map features.")

        # Detect the state-name field instead of assuming a property name.
        candidate_keys = [
            "NAME_1", "name_1", "NAME", "name", "ST_NM",
            "state", "State", "STATE_NAME", "state_name"
        ]
        properties = features[0].get("properties", {})
        property_key = next(
            (key for key in candidate_keys if key in properties),
            None
        )
        if property_key is None:
            raise ValueError(
                "Could not find a state-name field in the GeoJSON. "
                f"Available properties: {list(properties.keys())}"
            )

        geo_names = [
            feature.get("properties", {}).get(property_key)
            for feature in features
        ]
        geo_lookup = {
            normalize_state_name(name): name
            for name in geo_names if name is not None
        }

        # Match Excel state names to the actual names in the GeoJSON.
        def find_geojson_name(state_name):
            key = normalize_state_name(state_name)
            if key in geo_lookup:
                return geo_lookup[key]
            alias = state_aliases.get(key)
            if alias and alias in geo_lookup:
                return geo_lookup[alias]
            return None

        map_data["Map_State"] = map_data["State_Name"].apply(
            find_geojson_name
        )
        matched_data = map_data.dropna(subset=["Map_State"]).copy()

        if matched_data.empty:
            raise ValueError(
                "No state names in the Excel data matched the GeoJSON. "
                f"GeoJSON state-name field detected: {property_key}. "
                f"Example GeoJSON names: {geo_names[:8]}"
            )

        fig = px.choropleth(
            matched_data,
            geojson=india_geojson,
            locations="Map_State",
            featureidkey=f"properties.{property_key}",
            color="Production_Normalized",
            hover_name="State_Name",
            hover_data={
                "Production_Normalized": ":,.2f",
                "Map_State": False
            },
            color_continuous_scale="Greens",
            title="Agricultural Production Across Indian States"
        )

        fig.update_geos(
            fitbounds="locations",
            visible=False
        )
        fig.update_layout(
            height=600,
            margin=dict(l=0, r=0, t=60, b=0),
            paper_bgcolor="white",
            plot_bgcolor="white"
        )

        st.plotly_chart(
            style_chart(fig, 600),
            use_container_width=True
        )

        unmatched = map_data[map_data["Map_State"].isna()]["State_Name"].tolist()
        if unmatched:
            st.caption(
                "States not represented on this map source: "
                + ", ".join(unmatched)
            )

    except Exception as e:
        st.warning(
            "The state map could not be displayed. "
            "The other dashboard charts are still available."
        )
        st.caption(f"Map diagnostic: {e}")


# =====================================================
# 12. FARMER DASHBOARD
# =====================================================

elif page == "Farmer's View":

    st.header(
        "👨‍🌾 Farmer's Dashboard"
    )

    st.info(
        "Explore historical crop yield and seasonal "
        "performance to support regional farming decisions."
    )

    show_kpis()

    st.markdown("---")

    left, right = st.columns(2)

    # CROP YIELD

    with left:

        crop_yield = (
            filtered.groupby("Crop")["Yield"]
            .mean()
            .nlargest(10)
            .reset_index()
            .sort_values("Yield")
        )

        fig = px.bar(
            crop_yield,
            x="Yield",
            y="Crop",
            orientation="h",
            title="Top 10 Crops by Average Yield",
            color="Yield",
            color_continuous_scale="Greens"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # SEASONAL ANALYSIS

    with right:

        seasonal = (
            filtered.groupby("Season")[
                "Production_Normalized"
            ]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            seasonal,
            x="Season",
            y="Production_Normalized",
            title="Production by Growing Season",
            color="Production_Normalized",
            color_continuous_scale="Teal"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # INDIVIDUAL CROP ANALYSIS

    st.subheader(
        "🔎 Individual Crop Analysis"
    )

    selected_crop = st.selectbox(
        "Choose a crop",
        sorted(filtered["Crop"].unique())
    )

    crop_filtered = filtered[
        filtered["Crop"] == selected_crop
    ]

    crop_yearly = (
        crop_filtered.groupby("Crop_Year_Numeric")[
            "Yield"
        ]
        .mean()
        .reset_index()
        .sort_values("Crop_Year_Numeric")
    )

    fig = px.line(
        crop_yearly,
        x="Crop_Year_Numeric",
        y="Yield",
        markers=True,
        title=f"{selected_crop} - Historical Yield Trend"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    # CROP DETAILS

    st.subheader(
        "Crop Performance Details"
    )

    crop_details = (
        filtered.groupby("Crop")
        .agg(
            Average_Yield=("Yield", "mean"),
            Total_Area=("Area", "sum"),
            Normalized_Production=(
                "Production_Normalized", "sum"
            )
        )
        .sort_values(
            "Average_Yield",
            ascending=False
        )
        .reset_index()
    )

    st.dataframe(
        crop_details,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 13. POLICY ANALYST DASHBOARD
# =====================================================

elif page == "Policy Analyst's View":

    st.header(
        "🏛️ Government Policy Analyst Dashboard"
    )

    st.info(
        "Compare regional agricultural productivity, examine "
        "historical trends and identify areas for further investigation."
    )

    show_kpis()

    st.markdown("---")

    state_data = (
        filtered.groupby("State_Name")
        .agg(
            Production=("Production_Normalized", "sum"),
            Average_Yield=("Yield", "mean"),
            Cultivated_Area=("Area", "sum")
        )
        .reset_index()
    )

    left, right = st.columns(2)

    # LEADING STATES

    with left:

        leading = state_data.nlargest(
            10, "Production"
        )

        fig = px.bar(
            leading,
            x="Production",
            y="State_Name",
            orientation="h",
            title="Top 10 States by Production",
            color="Production",
            color_continuous_scale="Greens"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # LOW YIELD STATES

    with right:

        low_yield = state_data.nsmallest(
            10, "Average_Yield"
        )

        fig = px.bar(
            low_yield,
            x="Average_Yield",
            y="State_Name",
            orientation="h",
            title="10 States with Lowest Average Yield",
            color="Average_Yield",
            color_continuous_scale="Oranges"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # CULTIVATED AREA

    st.subheader(
        "State-wise Cultivated Area Comparison"
    )

    area_data = state_data.sort_values(
        "Cultivated_Area",
        ascending=False
    ).head(15)

    fig = px.bar(
        area_data,
        x="State_Name",
        y="Cultivated_Area",
        title="Top 15 States by Cultivated Area",
        color="Cultivated_Area",
        color_continuous_scale="Teal"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    # STATE PERFORMANCE TABLE

    st.subheader(
        "State Performance Table"
    )

    st.dataframe(
        state_data.sort_values(
            "Average_Yield",
            ascending=True
        ),
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 14. INVESTOR DASHBOARD
# =====================================================

elif page == "Investor's View":

    st.header(
        "💼 Agribusiness Investor Dashboard"
    )

    st.info(
        "Explore historical production trends, crop performance "
        "and regional production patterns for investment research."
    )

    show_kpis()

    st.markdown("---")

    left, right = st.columns(2)

    # LEADING CROPS

    with left:

        crop_data = (
            filtered.groupby("Crop")[
                "Production_Normalized"
            ]
            .sum()
            .nlargest(10)
            .reset_index()
        )

        fig = px.bar(
            crop_data,
            x="Crop",
            y="Production_Normalized",
            title="Leading Crops by Normalized Production",
            color="Production_Normalized",
            color_continuous_scale="Greens"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # LEADING STATES

    with right:

        state_data = (
            filtered.groupby("State_Name")[
                "Production_Normalized"
            ]
            .sum()
            .nlargest(10)
            .reset_index()
        )

        fig = px.bar(
            state_data,
            x="Production_Normalized",
            y="State_Name",
            orientation="h",
            title="Leading Agricultural States",
            color="Production_Normalized",
            color_continuous_scale="Teal"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # HISTORICAL PRODUCTION TREND

    yearly = (
        filtered.groupby("Crop_Year_Numeric")[
            "Production_Normalized"
        ]
        .sum()
        .reset_index()
        .sort_values("Crop_Year_Numeric")
    )

    fig = px.line(
        yearly,
        x="Crop_Year_Numeric",
        y="Production_Normalized",
        markers=True,
        title="Historical Agricultural Production Trend"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    # YEAR-ON-YEAR GROWTH

    st.subheader(
        "Year-on-Year Production Change"
    )

    yearly["Growth_Percentage"] = (
        yearly["Production_Normalized"]
        .pct_change() * 100
    )

    growth_data = yearly.dropna(
        subset=["Growth_Percentage"]
    )

    fig = px.bar(
        growth_data,
        x="Crop_Year_Numeric",
        y="Growth_Percentage",
        title="Year-wise Production Change (%)",
        color="Growth_Percentage",
        color_continuous_scale="RdYlGn"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    st.caption(
        "Historical production changes are descriptive, not forecasts "
        "or guaranteed investment returns. Verify comparable units "
        "before making investment comparisons."
    )


# =====================================================
# 15. FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    f"""
    <div style="text-align:center;
                color:#64776a;
                padding:15px;">

        <b>India's Agricultural Crop Production Analysis</b><br>

        Data Analytics Project |
        Historical Data {min_year}–{max_year}<br>

        Developed using Python, Pandas, Plotly and Streamlit

    </div>
    """,
    unsafe_allow_html=True
)
