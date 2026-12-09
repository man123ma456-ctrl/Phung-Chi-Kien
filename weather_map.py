import json
from datetime import date, timedelta

import folium
import pandas as pd
import plotly.express as px
import requests
import streamlit as st
from streamlit_folium import st_folium

st.set_page_config(page_title="Bản đồ & Thời tiết", layout="wide")

TINH = "Bắc Ninh"
GEOJSON_PATH = "data/tinh.geojson"

DIEM = {
    "Thành phố Bắc Giang": (21.2819, 106.1975),
    "Thành phố Bắc Ninh": (21.1861, 106.0763),
}


@st.cache_data
def load_geojson(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


@st.cache_data(ttl=3600)
def load_weather(lat, lon, start, end):
    url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude": lat,
        "longitude": lon,
        "start_date": start,
        "end_date": end,
        "daily": "temperature_2m_max,temperature_2m_min,temperature_2m_mean,"
                 "precipitation_sum,wind_speed_10m_max",
        "timezone": "Asia/Bangkok",
    }
    r = requests.get(url, params=params, timeout=30)
    r.raise_for_status()
    df = pd.DataFrame(r.json()["daily"])
    df["time"] = pd.to_datetime(df["time"])
    return df


st.title(f"Bản đồ hành chính & thời tiết – {TINH}")
import os
st.write("Thư mục chạy:", os.getcwd())
st.write("Thư mục chứa weather_map.py:", os.listdir(os.path.dirname(os.path.abspath(__file__))))
data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
st.write("Trong data/:", os.listdir(data_dir) if os.path.isdir(data_dir) else "KHÔNG CÓ thư mục data")
gj = load_geojson(GEOJSON_PATH)

# ---- Thanh bên (bấm mũi tên >> ở góc trái trên cùng để mở) ----
diem = st.sidebar.selectbox("Điểm lấy dữ liệu thời tiết", list(DIEM.keys()))
LAT, LON = DIEM[diem]

props = list(gj["features"][0]["properties"].keys())
default_idx = props.index("ten_file") if "ten_file" in props else 0
name_field = st.sidebar.selectbox(
    "Trường hiển thị tên xã/phường", props, index=default_idx
)

# ---- Bản đồ ----
m = folium.Map(location=[LAT, LON], zoom_start=11, tiles="OpenStreetMap")
folium.GeoJson(
    gj,
    style_function=lambda _: {"color": "#1f77b4", "weight": 1, "fillOpacity": 0.15},
    highlight_function=lambda _: {"weight": 3, "fillOpacity": 0.35},
    tooltip=folium.GeoJsonTooltip(fields=[name_field], aliases=["Đơn vị:"]),
).add_to(m)
folium.CircleMarker(
    [LAT, LON],
    radius=7,
    color="red",
    fill=True,
    fill_opacity=0.9,
    tooltip=f"Điểm lấy thời tiết: {diem}",
).add_to(m)
st_folium(m, height=500, use_container_width=True)

# ---- Thời tiết ----
start = "2026-01-01"
end = (date.today() - timedelta(days=3)).isoformat()
df = load_weather(LAT, LON, start, end)

st.subheader(f"Thời tiết {diem} ({start} → {end})")

c1, c2, c3 = st.columns(3)
c1.metric("Nhiệt độ TB", f"{df['temperature_2m_mean'].mean():.1f} °C")
c2.metric("Tổng lượng mưa", f"{df['precipitation_sum'].sum():.0f} mm")
c3.metric("Gió mạnh nhất", f"{df['wind_speed_10m_max'].max():.1f} km/h")

st.plotly_chart(
    px.line(
        df,
        x="time",
        y=["temperature_2m_max", "temperature_2m_mean", "temperature_2m_min"],
        title="Nhiệt độ theo ngày (°C)",
    ),
    use_container_width=True,
)
st.plotly_chart(
    px.bar(df, x="time", y="precipitation_sum", title="Lượng mưa theo ngày (mm)"),
    use_container_width=True,
)

monthly = (
    df.set_index("time")
    .resample("MS")
    .agg({"temperature_2m_mean": "mean", "precipitation_sum": "sum"})
    .reset_index()
)
st.dataframe(monthly)
