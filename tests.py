import networkx as nx
from Features import Flow

g = nx.DiGraph()
g.add_edges_from([(1, 2), (1, 3)])
print Flow.FlowSum(g)