Delhi Disaster Evacuation Route Optimizer (Multi-page Streamlit app)
=================================================================

1) Requirements
   - Python 3.9+
   - Internet access for first run (to download Delhi OSM map). After caching, offline use is possible.
   - Recommended: create a virtual environment.

2) Setup (Linux / macOS)
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt

   (Windows)
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r requirements.txt

3) Run the app
   streamlit run app.py
   - Open the link shown in terminal (usually http://localhost:8501)

4) How to use (user flow)
   - Go to Safe Route Finder page
     * Click Load Delhi road network (cached) — this downloads and caches OSMnx graph to /data (first run only).
     * Choose Start and End from the dropdowns (no lat/lon required).
     * Adjust hazard impact factor (alpha) and press Compute Safe Route.
   - Go to Hazard Simulation page
     * Click Load Delhi road network (cached) (if not already loaded).
     * Select a region and hazard type; click Apply hazard to region.
     * Return to Safe Route Finder and re-compute routes to see hazard-aware results.

5) Offline usage
   - After initial download, the graph is cached in /data/delhi_cached.graphml. Use the app offline for demo after caching.

6) Files included
   - app.py (main)
   - pages/* (multi-page scripts)
   - utils/* (routing & hazard helpers)
   - locations.json (preset Delhi locations)
   - README.txt
