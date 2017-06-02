import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

def adjSpec(graphDic):
    t_list=np.array([])
    eigenval_list=np.array([])
    #for each t all its eigenvalues (eg) in a parallel list
    for T in graphDic.keys():
        for ev in np.nditer(nx.adjacency_spectrum(graphDic[T])):
            t_list=np.append(t_list, T)
            eigenval_list=np.append(eigenval_list, ev)

    #draw
    plt.plot(t_list, eigenval_list, 'ro')
    plt.show
    return 1
