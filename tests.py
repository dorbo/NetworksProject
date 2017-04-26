import matplotlib.pyplot as plt
import matplotlib.animation as animation
import networkx as nx
import numpy as np

g = nx.Graph()
g.add_edges_from([(1, 2), (1, 3)])
a = nx.to_numpy_matrix(g)
l = nx.laplacian_matrix(g)
print l
print l.todense()
