import CreatingProbabilityGraph
import sys

sys.path.append('../')
from Features import motifsN
from Features import density
from Features import betweenness
from Features import Flow
from Features import smallworld
import matplotlib.pyplot as plt


def plotF():
    graph_name = '..\data\graphs\signaling_pathways_2004.txt'
    dictSnapshots = CreatingProbabilityGraph.snapshots(graph_name)

    fig = plt.figure()
    ax1 = fig.add_subplot(1, 1, 1)

    Ts = sorted(dictSnapshots.keys())
    res = []

    for T in Ts:
        res.append(smallworld.smallworld(dictSnapshots[T]))


    ax1.clear()
    ax1.plot(Ts, res)
    plt.show()


plotF()

def allgraphs():
    graph_name1 = '..\data\graphs\signaling_pathways_2004.txt'
    graph_name2 = '..\data\graphs\signaling_pathways_2006.txt'
    dictSnapshots1 = CreatingProbabilityGraph.snapshots(graph_name1)
    dictSnapshots2 = CreatingProbabilityGraph.snapshots(graph_name2)

    Ts = sorted(dictSnapshots1.keys())
    res1 = []
    res2 = []

    for T in Ts:
        res1.append(density.density(dictSnapshots1[T]))
        res2.append(density.density(dictSnapshots2[T]))

    plt.subplot(211)
    plt.plot(Ts, res1)
    plt.subplot(212)
    plt.plot(Ts, res2)
    plt.show()


# allgraphs()


"""
    fig = plt.figure()
    ax1 = fig.add_subplot(1, 1, 1)
    ax1.clear()
    ax1.plot(Ts1, res1)
    plt.figure(1)
"""


"""
    t_list=[]
	eg_list=[]
	for T in Ts:
		for eg in laplacian.lapSpec(dictSnapshots[T]):
			t_list.extend(eg)
			eg_list.extend(T)

	plt.plot(t_list, eg_list)
	plt.show()
"""""
