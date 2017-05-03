import matplotlib.pyplot as plt
import matplotlib.animation as animation
import networkx as nx
import numpy as np

g = nx.DiGraph()
g.add_edges_from([(1, 2), (1, 3)])
print nx.to_numpy_matrix(g)
print nx.average_degree_connectivity(g)
print nx.average_degree_connectivity(g, 'out', 'in')
print nx.average_degree_connectivity(g, 'in', 'out')
