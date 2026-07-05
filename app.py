import streamlit as st
st.set_page_config(page_title='Delhi Evacuation Optimizer', layout='wide')
st.title('Delhi Disaster Evacuation Route Optimizer')
st.markdown('''
This multi-page app helps compute hazard-aware evacuation routes inside Delhi.
Use the **Safe Route Finder** page to pick start/end locations (no lat/lon required).
Use **Hazard Simulation** to apply user-controlled hazards to regions.
''')
st.markdown('---')
st.markdown('**Pages:**\n- Safe Route Finder\n- Hazard Simulation\n- About / Documentation')
st.markdown('---')
st.info('Make sure to first load the Delhi road network from the Safe Route Finder page (it will cache the graph locally).')
