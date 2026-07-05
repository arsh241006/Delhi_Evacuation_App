import os
import networkx as nx
import osmnx as ox

CACHE_DIR = os.path.join("data")
os.makedirs(CACHE_DIR, exist_ok=True)


def load_graph(
    place_name="Delhi, India",
    network_type="drive",
    cache_name="delhi_cached.graphml"
):
    path = os.path.join(CACHE_DIR, cache_name)

    if os.path.exists(path):
        G = ox.load_graphml(path)
    else:
        # Download the road network from OpenStreetMap
        G = ox.graph_from_place(
            place_name,
            network_type=network_type
        )

        # Save the graph for future use
        ox.save_graphml(G, path)

    return G


def compute_safe_path(
    G,
    origin_point,
    destination_point,
    hazard_attr="hazard_score",
    alpha=5.0,
    use_astar=False
):
    # origin_point and destination_point are (lat, lon)
    orig_node = ox.distance.nearest_nodes(
        G,
        origin_point[1],
        origin_point[0]
    )

    dest_node = ox.distance.nearest_nodes(
        G,
        destination_point[1],
        destination_point[0]
    )

    def weight(u, v, data):
        # For MultiDiGraph, data may be a dict of edge dictionaries
        if "length" in data:
            length = data.get("length", 1.0)
            hazard = data.get(hazard_attr, 0.0)
        else:
            edge_data = min(
                data.values(),
                key=lambda x: x.get("length", 1.0)
            )
            length = edge_data.get("length", 1.0)
            hazard = edge_data.get(hazard_attr, 0.0)

        return length * (1.0 + alpha * float(hazard))

    if use_astar:
        path = nx.astar_path(
            G,
            orig_node,
            dest_node,
            weight=weight
        )
    else:
        path = nx.shortest_path(
            G,
            orig_node,
            dest_node,
            weight=weight
        )

    return path


def path_to_coords(G, path):
    return [
        (G.nodes[node]["y"], G.nodes[node]["x"])
        for node in path
    ]
