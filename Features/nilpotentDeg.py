import networkx as nx
import numpy as np


def nilpotentDeg(graph):
    a = nx.to_numpy_matrix(graph)
    n, k = a.shape
    a_i = a
    for i in range(n + 1):
        if np.all(a_i == 0):
            return i + 1
        a_i = np.dot(a_i, a)
    return -1
