"""
توصية بالمسارات باستخدام خوارزمية Dijkstra
"""

import networkx as nx

def recommend_route(graph_data, start, end):
    G = nx.Graph()
    for edge in graph_data:
        G.add_edge(edge['from'], edge['to'], weight=edge['weight'])
    path = nx.shortest_path(G, source=start, target=end, weight='weight')
    return path
