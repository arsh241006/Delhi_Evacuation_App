import streamlit as st
st.title('About / Documentation')
st.markdown('''
**Project:** Delhi Disaster Evacuation Route Optimizer (Multi-page Streamlit app)\n
**Purpose:** Compute hazard-aware evacuation routes using OSM road network and user-controlled hazard simulation.\n
**How it works:** Load the Delhi OSM road graph (cached) -> Apply hazards in Hazard Simulation -> Compute route in Safe Route Finder.\n
**Libraries:** OSMnx, NetworkX, Folium, Streamlit.\n
**Notes:** The graph is cached in `/data/delhi_cached.graphml` on first load to support offline usage after first run.\n
**Limitations:** Prototype — integrate live hazard feeds for production usage.\n
''')
st.markdown('---')
st.markdown('**Step-by-step run instructions are included in the project root README.txt**')
