import networkx as nx
import numpy as np


def nilpotentDeg(G):
    A = nx.adjacency_matrix(G)
    n, k = A.shape
    B = A.todense()
    for i in range(n + 1):
        if not (np.all(B != 0)):
            return i + 1
        B = np.dot(B, A)
    return -1
