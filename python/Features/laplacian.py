import networkx as nx
import matplotlib as plt


def lapSpec (graphDic):
    t_list=[]
    eigenval_list=[]
    #for each t all its eigenvalus (eg) in a parallel list
    for T in graphDic:
        for ev in nx.laplacian_spectrum(graphDic[T]):
            t_list.extend(T)
            eigenval_list.extend(ev)

    #draw
    plt.plot(t_list, eigenval_list)



def algebraic_connectivity (graphDic):
    t_list=[]
    ac_list=[]
    #This eigenvalue is greater than 0 if and only if G is a connected graph.
    # This is a corollary to the fact that the number of times 0 appears as an eigenvalue in the Laplacian
    # is the number of connected components in the graph.
    #wikipedia
    for T in graphDic:
        graph=Gc = max(nx.connected_component_subgraphs(graphDic[T]), key=len)
        for ev in algebraic_connectivity(graph):
            t_list.extend(T)
            ac_list.extend(ev)

    #draw
    plt.plot(t_list, ac_list)