import matplotlib.pyplot as plt
import matplotlib.animation as animation
import networkx as nx
import numpy as np

g = nx.DiGraph()
g.add_edges_from([(1,2), (1,3), (2,3)])
print nx.transitivity(g)