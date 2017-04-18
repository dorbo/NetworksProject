import random
import numpy as np
import Main.initGraphS


def snapshots(file, numOfSnaps):
    graph = Main.initGraphS.init_Prob_graph(False, file, True, False)
    Ts = range(0, 10, 10/numOfSnaps)
    dict = {}
    for T in Ts:
        g = singleSnapshot(graph, T)
        dict[T] = g
    return dict


def singleSnapshot(graph, T):
    snap = graph.copy()
    for edge in graph.edges(data='p_i'):
        x = random.uniform(0, 1)
        if x <= np.exp(-edge[2]/T):
            snap.remove_edge(edge)
    return snap
