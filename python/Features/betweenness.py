import networkx as nx

def betweenness(graph):
    max=0
    for v in graph.nodes():
        if max<nx.betweenness(graph,v):
          max=  nx.betweenness(graph,v)
    return max