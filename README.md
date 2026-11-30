# Europe Map

An interactive historical map of Europe built with Streamlit, GeoPandas, and
PyDeck. Map data files are read from the project directory and named
`world_<year>.geojson`; the year selector uses the files that are present.
The Streamlit entry point is `europe.py`; historical data preparation and map
rendering are kept in `map_data.py` and `map_visualization.py`. Countries use
distinct fills and their names are shown directly on the map.

## Run locally

```bash
python -m pip install -r requirements.txt
streamlit run europe.py
```

## Deploy on Streamlit Community Cloud

1. Push this repository to GitHub.
2. In [Streamlit Community Cloud](https://share.streamlit.io/), create an app
   from the repository's `main` branch.
3. Set the app's main file path to `europe.py` and deploy.

Keep the required `world_<year>.geojson` data files in the repository beside
`europe.py` so they are available to the deployed app.
