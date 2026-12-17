from aocd.models import Puzzle
import networkx as nx

puzzle = Puzzle(year=2026, day=6)
inp = puzzle.input_data
inp = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

G = nx.Graph()
for row in inp.splitlines():
    from_node, to_nodes_str = row.split("-")
    to_nodes = to_nodes_str.split(",")
    print(from_node, to_nodes)
    for tn in to_nodes:
        G.add_edge(from_node, tn)

corners = []
edges = []
for n in G.nodes:
    num_neighbours = len(G.adj[n])
    if num_neighbours == 2:
        corners.append(n)
    elif num_neighbours == 3:
        edges.append(n)

print(corners)
print(edges)
