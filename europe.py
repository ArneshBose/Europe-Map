import streamlit as st

from map_data import HISTORICAL_EVENTS, YEARS, load_europe
from map_visualization import create_map

st.set_page_config(page_title="Historical Europe Map", page_icon="🗺️", layout="wide")

st.title("Europe Map", text_alignment="center")
st.sidebar.header("Select a century", text_alignment="center")

century = st.sidebar.select_slider("Year", options=YEARS, value=1500)

st.sidebar.markdown("---")
st.sidebar.header("Map Layers", text_alignment="center")
show_borders = st.sidebar.checkbox("Show Borders", value=True)
show_cities = st.sidebar.checkbox("Show Major Capital Cities", value=True)
show_battles = st.sidebar.checkbox("Show Major Conflicts", value=False)

st.sidebar.markdown("---")
st.sidebar.header("Key Historical Events:", text_alignment="center")
st.sidebar.write(HISTORICAL_EVENTS[century])

europe = load_europe(century)
deck = create_map(europe, show_borders)
st.pydeck_chart(deck, width="stretch", height=650)
