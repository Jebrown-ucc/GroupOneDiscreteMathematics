import matplotlib.pyplot as plt
import networkx as nx

# Create a simple graph representing a road network
G = nx.Graph()

# Add nodes (intersections)
G.add_nodes_from(["Home", "A", "B", "C", "D", "E", "Work"])

# Add edges (roads) with weights (travel time in minutes)
roads = [
    ("Home", "A", 5),
    ("Home", "B", 8),
    ("A", "C", 3),
    ("B", "C", 2),
    ("B", "D", 4),
    ("C", "E", 6),
    ("D", "E", 1),
    ("D", "Work", 7),
    ("E", "Work", 4)
]
for (start, end, weight) in roads:
    G.add_edge(start, end, weight=weight)

# Calculate the shortest path from 'Home' to 'Work' using Dijkstra's algorithm
shortest_path = nx.dijkstra_path(G, source="Home", target="Work", weight='weight')
print(f"Optimal path from Home to Work: {shortest_path}")

# Prepare for visualization
pos = nx.spring_layout(G, seed=7)  # Positions for all nodes
nx.draw_networkx_nodes(G, pos, node_color='lightblue', node_size=500)
nx.draw_networkx_labels(G, pos)

# Draw all edges
nx.draw_networkx_edges(G, pos, edgelist=G.edges(), edge_color='gray', width=1)

# Highlight the edges in the shortest path
path_edges = list(zip(shortest_path, shortest_path[1:]))
nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=3)

# Draw edge labels (weights)
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

# Display the graph
plt.title("Road Network with Shortest Path (Dijkstra's Algorithm)")
plt.axis('off')
plt.show()