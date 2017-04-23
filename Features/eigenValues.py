import networkx as nx
import scipy as sp
#import numpy.linalg as LA


def maxEiegenValues(G):
    A = nx.adjacency_matrix(G)
    eigVals = sp.linalg.eigvals(A.todense())
    return max(abs(eigVals))


def minEiegenValues(G):
    A = nx.adjacency_matrix(G)
    eigVals = sp.linalg.eigvals(A.todense())
    return min(abs(eigVals))
