import geopandas as gpd
import pydeck as pdk
from shapely.geometry import box

WORLD_FRAME = box(-180, -85, 180, 85)
SEA_COLOR = [175, 212, 242]


def create_map(europe: gpd.GeoDataFrame, show_borders: bool) -> pdk.Deck:

    sea_layer = pdk.Layer(
        "GeoJsonLayer",
        data=gpd.GeoSeries([WORLD_FRAME], crs="EPSG:4326").__geo_interface__,
        filled=True,
        stroked=False,
        get_fill_color=SEA_COLOR + [255],
        pickable=False,
    )

    countries_layer = pdk.Layer(
        "GeoJsonLayer",
        data=europe.__geo_interface__,
        pickable=True,
        filled=True,
        stroked=show_borders,
        get_fill_color="properties.fill_color",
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
    return pdk.Deck(
        layers=[sea_layer, countries_layer],
        initial_view_state=view,
        map_provider=None,
        map_style=None,
        tooltip={"text": "{NAME}"},
    )