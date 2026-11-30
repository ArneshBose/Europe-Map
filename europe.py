from pathlib import Path

import geopandas as gpd
import pydeck as pdk
import streamlit as st
from shapely.geometry import Polygon, box

st.set_page_config(page_title="Historical Europe Map", page_icon="🗺️", layout="wide")

st.title("Europe Map", text_alignment="center")
st.sidebar.header("Select a century", text_alignment="center")

DATA_DIR = Path(__file__).parent
available_years = sorted(
    int(path.stem.removeprefix("world_"))
    for path in DATA_DIR.glob("world_*.geojson")
    if path.stem.removeprefix("world_").isdigit()
)
if not available_years:
    st.error("No map data found. Add a world_<year>.geojson file beside europe.py.")
    st.stop()

default_year = 1500 if 1500 in available_years else available_years[-1]
if len(available_years) > 1:
    century = st.sidebar.select_slider(
        "Year",
        options=available_years,
        value=default_year,
    )
else:
    century = available_years[0]
    st.sidebar.write(f"Year: {century}")

st.sidebar.markdown("---")
st.sidebar.header("Map Layers", text_alignment="center")
show_borders = st.sidebar.checkbox("Show Borders", value=True)
show_cities = st.sidebar.checkbox("Show Major Capital Cities", value=True)
show_battles = st.sidebar.checkbox("Show Major Conflicts", value=False)

st.sidebar.markdown("---")
st.sidebar.header("Key Historical Events:", text_alignment="center")
if century == 1200:
    st.sidebar.write("Fourth Crusade (1204), Magna Carta (1215), Mongol invasion of Europe (1241), Byzantines recapture Constantinople (1261)")
elif century == 1300:
    st.sidebar.write("Black Death (1347-1351), Hundred Years' War begins (1337), Rise of the Ottoman Empire (1299)")
elif century == 1400:
    st.sidebar.write("Fall of Constantinople (1453), Printing press invented (1440), Age of Exploration begins (late 1400s)")
elif century == 1500:
    st.sidebar.write("Protestant Reformation (1517), Spanish conquest of the Americas (1492-1572), Renaissance flourishes in Europe")
elif century == 1600:
    st.sidebar.write("Thirty Years' War (1618-1648), English Civil War (1642-1651), Scientific Revolution advances")
elif century == 1700:
    st.sidebar.write("Enlightenment ideas spread, Industrial Revolution begins (late 1700s), American Revolution (1775-1783)")
else:
    st.sidebar.write("No historical events are configured for this year.")


EUROPE_OUTLINE = Polygon([
    (-25, 72), (-25, 43), (-12, 36.0), (-5.6, 35.97), (-2, 36.2), (0, 37.0),
    (5, 38.0), (8.5, 38.4), (11.2, 37.5), (12.0, 36.0), (14.0, 35.6),
    (20, 34.6), (24, 34.5), (27.0, 35.2), (26.9, 36.6), (26.3, 38.0),
    (26.0, 39.6), (26.2, 40.05), (26.7, 40.4), (28.0, 40.75), (29.05, 41.1),
    (29.6, 41.4), (32, 42.3), (36, 42.4), (38, 41.7), (39.0, 43.6),
    (41.0, 43.4), (43.5, 42.9), (46.0, 41.9), (48.5, 41.4), (49.5, 41.0),
    (50, 43), (51.5, 46.5), (51.9, 47.0), (51.4, 51.2), (55.1, 51.8),
    (58.5, 51.2), (59.5, 55), (59.5, 60), (60, 64), (66, 69), (68, 72),
])

WORLD_FRAME = box(-180, -85, 180, 85)
SEA_COLOR = [214, 228, 240]

@st.cache_data
def load_europe(year: int) -> dict:
    world = gpd.read_file(DATA_DIR / f"world_{year}.geojson")
    if world.crs is not None:
        world = world.to_crs("EPSG:4326")
    europe = gpd.clip(world, EUROPE_OUTLINE)
    europe = europe[~europe.geometry.is_empty]
    europe["NAME"] = europe["NAME"].fillna("Unclaimed territory")
    return europe.__geo_interface__


europe_geojson = load_europe(century)

sea_layer = pdk.Layer(
    "GeoJsonLayer",
    data=gpd.GeoSeries([WORLD_FRAME], crs="EPSG:4326").__geo_interface__,
    filled=True,
    stroked=False,
    get_fill_color=SEA_COLOR + [255], 
    pickable=False,
)

europe_layer = pdk.Layer(
    "GeoJsonLayer",
    data=europe_geojson,
    pickable=True,
    filled=True,
    stroked=show_borders,
    get_fill_color=[100, 140, 190, 255],  
    get_line_color=[0, 0, 0],
    line_width_min_pixels=1,
)

view = pdk.ViewState(
    latitude=55,
    longitude=18,
    zoom=3.2,
    min_zoom=3,
    max_zoom=8,
)

deck = pdk.Deck(
    layers=[sea_layer, europe_layer], 
    initial_view_state=view,
    map_provider=None,
    map_style=None,
    tooltip={"text": "{NAME}"},
)

st.pydeck_chart(deck, width="stretch", height=650)
