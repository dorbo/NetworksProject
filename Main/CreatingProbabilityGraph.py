import random
import numpy as np
import initGraphS


def snapshots(file_name):
    graph = initGraphS.init_Prob_graph(False, file_name, True, False)
    Ts = np.arange(0, 10, 0.05)
    dict = {}
    for T in Ts:
        g = singleSnapshot(graph, T)
        dict[T] = g
    return dict


def singleSnapshot(graph, T):
    snap = graph.copy()
    for edge in graph.edges(data='p_i'):
        x = random.uniform(0, 1)
        if T != 0:
            if x <= np.exp(-edge[2]/T):
                snap.remove_edge(edge[0], edge[1])
        else:
            if x <= 0:
                snap.remove_edge(edge[0], edge[1])
    return snap
