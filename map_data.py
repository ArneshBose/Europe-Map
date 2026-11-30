import colorsys
from pathlib import Path

import geopandas as gpd
from shapely.geometry import Polygon

YEARS = (1200, 1300, 1400, 1500, 1600, 1700)

HISTORICAL_EVENTS = {
    1200: (
        "Fourth Crusade (1204), Magna Carta (1215), Mongol invasion of Europe "
        "(1241), Byzantines recapture Constantinople (1261)"
    ),
    1300: (
        "Black Death (1347-1351), Hundred Years' War begins (1337), Rise of the "
        "Ottoman Empire (1299)"
    ),
    1400: (
        "Fall of Constantinople (1453), Printing press invented (1440), Age of "
        "Exploration begins (late 1400s)"
    ),
    1500: (
        "Protestant Reformation (1517), Spanish conquest of the Americas "
        "(1492-1572), Renaissance flourishes in Europe"
    ),
    1600: (
        "Thirty Years' War (1618-1648), English Civil War (1642-1651), "
        "Scientific Revolution advances"
    ),
    1700: (
        "Enlightenment ideas spread, Industrial Revolution begins (late 1700s), "
        "American Revolution (1775-1783)"
    ),
}

EUROPE_OUTLINE = Polygon(
    [
        (-25, 72), (-25, 43), (-12, 36.0), (-5.6, 35.97), (-2, 36.2),
        (0, 37.0), (5, 38.0), (8.5, 38.4), (11.2, 37.5), (12.0, 36.0),
        (14.0, 35.6), (20, 34.6), (24, 34.5), (27.0, 35.2), (26.9, 36.6),
        (26.3, 38.0), (26.0, 39.6), (26.2, 40.05), (26.7, 40.4),
        (28.0, 40.75), (29.05, 41.1), (29.6, 41.4), (32, 42.3),
        (36, 42.4), (38, 41.7), (39.0, 43.6), (41.0, 43.4), (43.5, 42.9),
        (46.0, 41.9), (48.5, 41.4), (49.5, 41.0), (50, 43), (51.5, 46.5),
        (51.9, 47.0), (51.4, 51.2), (55.1, 51.8), (58.5, 51.2),
        (59.5, 55), (59.5, 60), (60, 64), (66, 69), (68, 72),
    ]
)


def load_europe(year: int) -> gpd.GeoDataFrame:
    if year not in YEARS:
        raise ValueError(f"Unsupported map year: {year}")

    world = gpd.read_file(Path(__file__).parent / f"world_{year}.geojson")
    if world.crs is None:
        world = world.set_crs("EPSG:4326")
    else:
        world = world.to_crs("EPSG:4326")

    europe = gpd.clip(world, EUROPE_OUTLINE)
    europe = europe[~europe.geometry.is_empty].copy()
    europe["NAME"] = europe["NAME"].fillna("Unclaimed territory")

    country_names = sorted(europe["NAME"].unique())
    colors = {
        name: _country_color(index, len(country_names))
        for index, name in enumerate(country_names)
    }
    europe["fill_color"] = europe["NAME"].map(colors)
    return europe


def _country_color(index: int, count: int) -> list[int]:
    # Evenly distribute hues so each distinct country gets a distinct fill.
    hue = (index / max(count, 1) + 0.618033988749895) % 1
    red, green, blue = _hsl_to_rgb(hue, 0.68, 0.72)
    return [red, green, blue, 255]


def _hsl_to_rgb(hue: float, saturation: float, lightness: float) -> tuple[int, int, int]:
    red, green, blue = colorsys.hls_to_rgb(hue, lightness, saturation)
    return round(red * 255), round(green * 255), round(blue * 255)
