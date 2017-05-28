import networkx as nx

def density(graph):
    d=0.00000000
    n=nx.number_of_nodes(graph)
    t=nx.number_of_edges(graph)
    d=float(t/(n*(n-1)))
    return d
