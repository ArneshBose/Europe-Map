import geopandas as gpd
import pydeck as pdk
from pydeck.types import String
from shapely.geometry import box

WORLD_FRAME = box(-180, -85, 180, 85)
SEA_COLOR = [214, 228, 240]


def create_map(europe: gpd.GeoDataFrame, show_borders: bool) -> pdk.Deck:
    labels = _country_labels(europe)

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

    labels_layer = pdk.Layer(
        "TextLayer",
        data=labels,
        get_position="coordinates",
        get_text="name",
        get_size=10,
        get_color=[25, 25, 25, 255],
        font_family=String("Arial, sans-serif"),
        character_set=String("auto"),
        pickable=False,
    )

    view = pdk.ViewState(
        latitude=55,
        longitude=18,
        zoom=3.2,
        min_zoom=3,
        max_zoom=8,
    )
    return pdk.Deck(
        layers=[sea_layer, countries_layer, labels_layer],
        initial_view_state=view,
        map_provider=None,
        map_style=None,
        tooltip={"text": "{NAME}"},
    )


def _country_labels(europe: gpd.GeoDataFrame) -> list[dict]:
    projected = europe.to_crs("EPSG:3035")
    largest_indices = projected.geometry.area.sort_values(ascending=False).index
    largest_regions = europe.loc[largest_indices].drop_duplicates("NAME")
    labels = []
    for _, row in largest_regions.iterrows():
        point = row.geometry.representative_point()
        labels.append(
            {
                "name": row["NAME"],
                "coordinates": [point.x, point.y],
            }
        )
    return labels
