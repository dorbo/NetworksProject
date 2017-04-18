import networkx as nx
import numpy.linalg as LA


def maxEiegenValues(G):
    A = nx.adjacency_matrix(G)
    eigVals = LA.eigvals(A)
    return max(abs(eigVals))


def minEiegenValues(G):
    A = nx.adjacency_matrix(G)
    eigVals = LA.eigvals(A)
    return min(abs(eigVals))
