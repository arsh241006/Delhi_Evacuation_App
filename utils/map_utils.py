import folium
from folium import Marker, GeoJson
def folium_route_map(center, coords, hazards_geojson=None, start_name=None, end_name=None):
    m = folium.Map(location=center, zoom_start=12, tiles='OpenStreetMap')
    if hazards_geojson:
        GeoJson(hazards_geojson, name='Hazards').add_to(m)
    if coords and len(coords)>0:
        folium.PolyLine(locations=coords, weight=6, color='blue').add_to(m)
    if start_name:
        Marker(location=coords[0], popup=start_name).add_to(m)
    if end_name:
        Marker(location=coords[-1], popup=end_name).add_to(m)
    return m
