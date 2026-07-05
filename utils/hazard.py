import random
def apply_random_hazards(G, percent_edges=0.01, max_hazard=0.9, block_prob=0.2, seed=None):
    if seed is not None:
        random.seed(seed)
    edges = list(G.edges(keys=True, data=True))
    n = max(1, int(len(edges) * percent_edges))
    chosen = random.sample(edges, n)
    for u, v, k, data in chosen:
        if random.random() < block_prob:
            data['hazard_score'] = 1.0
            data['blocked'] = True
        else:
            data['hazard_score'] = random.uniform(0.2, max_hazard)
            data['blocked'] = False
        G[u][v][k].update(data)
    return G

def clear_hazards(G):
    for u, v, k, data in list(G.edges(keys=True, data=True)):
        data.pop('hazard_score', None)
        data.pop('blocked', None)
        G[u][v][k].update(data)
    return G

def apply_hazard_by_region(G, region_bbox, hazard_level=0.9):
    north, south, east, west = region_bbox
    for u, v, k, data in list(G.edges(keys=True, data=True)):
        uy = G.nodes[u]['y']; ux = G.nodes[u]['x']
        vy = G.nodes[v]['y']; vx = G.nodes[v]['x']
        mid_lat = (uy+vy)/2.0; mid_lon = (ux+vx)/2.0
        if south <= mid_lat <= north and west <= mid_lon <= east:
            data['hazard_score'] = hazard_level
            data['blocked'] = (hazard_level >= 0.9999)
            G[u][v][k].update(data)
    return G
