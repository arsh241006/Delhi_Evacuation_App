import streamlit as st
from utils.hazard import apply_hazard_by_region, clear_hazards
from utils.routing import load_graph
st.title('Hazard Simulation (user-controlled)')
st.markdown('Apply hazards by choosing a region and hazard type. Hazards change edge weights used by the routing engine.')
regions = {
    'Yamuna Floodplain (central)': (28.72, 28.58, 77.32, 77.08),
    'Connaught Place area': (28.66, 28.60, 77.24, 77.20),
    'Karol Bagh area': (28.66, 28.64, 77.20, 77.18),
    'Rohini cluster': (28.75, 28.70, 77.12, 77.10),
    'AIIMS - South Delhi': (28.58, 28.54, 77.22, 77.18)
}
if 'G' not in st.session_state:
    st.session_state.G_loaded = False

col1, col2 = st.columns([1,2])
with col1:
    if st.button('Load Delhi road network (cached)'):
        G = load_graph()
        st.session_state.G = G
        st.session_state.G_loaded = True
        st.success('Graph loaded and cached in /data.')
    if not st.session_state.get('G_loaded', False):
        st.warning('Graph not loaded.')
    region = st.selectbox('Choose region to apply hazard', list(regions.keys()))
    hazard_type = st.selectbox('Hazard type', ['Flood', 'Road block', 'High traffic'])
    level = st.slider('Hazard severity', 0.1, 1.0, 0.9)
    if st.button('Apply hazard to region'):
        if not st.session_state.get('G_loaded', False):
            st.error('Load the graph first.')
        else:
            G = st.session_state.G
            bbox = regions[region]
            G = apply_hazard_by_region(G, bbox, hazard_level=level)
            st.session_state.G = G
            st.success('Hazard applied: %s (%s)' % (region, hazard_type))
    if st.button('Clear hazards'):
        if not st.session_state.get('G_loaded', False):
            st.error('Load the graph first.')
        else:
            G = st.session_state.G
            G = clear_hazards(G)
            st.session_state.G = G
            st.success('Hazards cleared.')
with col2:
    st.info('After applying hazards, compute routes from the Safe Route Finder page to see updated routes.')
