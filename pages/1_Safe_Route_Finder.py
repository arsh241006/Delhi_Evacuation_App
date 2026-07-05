import streamlit as st
from utils.routing import load_graph, compute_safe_path, path_to_coords
from utils.map_utils import folium_route_map
from streamlit_folium import st_folium
import json
import os

st.set_page_config(layout="wide")
st.title("Safe Route Finder")
st.markdown("Pick start and end from dropdowns — lat/lon are not required.")

# Load locations
loc_file = "locations.json"
with open(loc_file, "r") as f:
    locations = json.load(f)

loc_names = list(locations.keys())

# Initialize session state variables
if "G_loaded" not in st.session_state:
    st.session_state.G_loaded = False

if "route_map" not in st.session_state:
    st.session_state.route_map = None

if "route_nodes" not in st.session_state:
    st.session_state.route_nodes = 0

col1, col2 = st.columns([1, 2])

with col1:
    if st.button("Load Delhi road network (cached)"):
        with st.spinner("Loading Delhi road network..."):
            G = load_graph()
            st.session_state.G = G
            st.session_state.G_loaded = True
        st.success("Graph loaded and cached in /data.")

    if not st.session_state.G_loaded:
        st.warning(
            "Graph not loaded — click the button to download/cache OSM data for Delhi."
        )

    start = st.selectbox("Start location", loc_names, index=0)
    end = st.selectbox("End location", loc_names, index=1)

    alpha = st.slider(
        "Hazard impact factor (alpha)",
        min_value=0.0,
        max_value=10.0,
        value=5.0,
    )

    use_astar = st.checkbox("Use A*", value=False)

    if st.button("Compute Safe Route"):
        if not st.session_state.G_loaded:
            st.error("Load the graph first.")
        else:
            with st.spinner("Computing route..."):
                G = st.session_state.G

                start_coord = locations[start]
                end_coord = locations[end]

                path = compute_safe_path(
                    G,
                    start_coord,
                    end_coord,
                    alpha=alpha,
                    use_astar=use_astar,
                )

                coords = path_to_coords(G, path)

                center = [
                    (start_coord[0] + end_coord[0]) / 2,
                    (start_coord[1] + end_coord[1]) / 2,
                ]

                st.session_state.route_map = folium_route_map(
                    center,
                    coords,
                    start_name=start,
                    end_name=end,
                )

                st.session_state.route_nodes = len(path)

# Display map in the right column
with col2:
    if st.session_state.route_map is not None:
        st_folium(
            st.session_state.route_map,
            width=1200,
            height=700,
        )
        st.success(
            f"Route computed with {st.session_state.route_nodes} nodes."
        )
    else:
        st.info("Compute a route to display the map.")
