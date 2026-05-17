from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(page_title="Clean Energy Trends", layout="wide")

DATA_PATH = Path(__file__).parent / "data" / "energy_trends.csv"
df = pd.read_csv(DATA_PATH)

st.title("Clean Energy Trends Dashboard")
st.caption("Track renewable adoption, emissions intensity, and grid reliability.")

regions = st.multiselect("Regions", sorted(df["region"].unique()), default=sorted(df["region"].unique()))
filtered = df[df["region"].isin(regions)]
latest = filtered[filtered["year"] == filtered["year"].max()]

col1, col2, col3 = st.columns(3)
col1.metric("Average renewable share", f"{latest['renewable_share'].mean():.1f}%")
col2.metric("Average emissions intensity", f"{latest['emissions_intensity'].mean():.0f} gCO2/kWh")
col3.metric("Average grid reliability", f"{latest['grid_reliability'].mean():.1f}%")

left, right = st.columns(2)
with left:
    st.plotly_chart(
        px.line(filtered, x="year", y="renewable_share", color="region", markers=True,
                title="Renewable share over time"),
        use_container_width=True,
    )
with right:
    st.plotly_chart(
        px.bar(latest, x="region", y="emissions_intensity", color="region",
               title="Latest emissions intensity"),
        use_container_width=True,
    )

st.dataframe(filtered.sort_values(["region", "year"]), use_container_width=True)
