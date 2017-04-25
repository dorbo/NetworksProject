import matplotlib.pyplot as plt
import matplotlib.animation as animation
import networkx as nx
import numpy as np

g = nx.Graph()
g.add_edges_from([(1, 2), (1, 3)])
a = nx.to_numpy_matrix(g)
x, y = a.shape
print np.dot(a, a)
b = np.zeros((3, 3))
print b
print np.all(b == 0)
print np.all(a == 0)
