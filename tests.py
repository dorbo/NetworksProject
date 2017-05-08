import matplotlib.pyplot as plt
import numpy as np
import networkx as nx


g = nx.DiGraph()
g.add_nodes_from([1, 2, 3])
g.add_edges_from([(1, 2), (2, 1)])
print g.number_of_nodes()

cc = nx.strongly_connected_component_subgraphs(g)
# a = list(cc)
for g in cc:
	print nx.number_of_nodes(g)
