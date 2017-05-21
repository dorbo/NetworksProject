import networkx as nx
import matplotlib as plt


def lapSpec (graphDic):
    t_list=[]
    eigenval_list=[]
    #for each t all its eigenvalues (eg) in a parallel list
    for T in graphDic:
        for ev in nx.adjacency_spectrum(graphDic[T]):
            t_list.extend(T)
            eigenval_list.extend(ev)

    #draw
    plt.plot(t_list, eigenval_list)

