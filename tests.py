import networkx as nx
from Features import Flow

g = nx.DiGraph()
<<<<<<< HEAD
g.add_edges_from([(1,2), (1,3), (2,3)])
print nx.transitivity(g)
=======
g.add_edges_from([(1, 2), (1, 3)])
print Flow.FlowSum(g)
>>>>>>> origin/master
