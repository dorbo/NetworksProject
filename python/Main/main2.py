import CreatingProbabilityGraph
import sys

sys.path.append('../')
from Features import motifsN
from Features import density
import matplotlib.pyplot as plt


def plotF():
    print 'choose graph: 0.insert new 1.sp2004 2.sp2006 3.allgraphs'  # the location of the input file
    choose = float(raw_input())
    if choose != 0:
        if choose == 1:
            graph_name = '..\data\graphs\signaling_pathways_2004.txt'
        elif choose == 2:
            graph_name = '..\data\graphs\signaling_pathways_2006.txt'
        elif choose==3:
            allgraphs()
            return
    else:
        graph_name = raw_input()

    dictSnapshots = CreatingProbabilityGraph.snapshots(graph_name)

    fig = plt.figure()
    ax1 = fig.add_subplot(1, 1, 1)

    Ts = sorted(dictSnapshots.keys())
    res = []

    for T in Ts:
        res.append(motifsN.motif_n(dictSnapshots[T],3))


    ax1.clear()
    ax1.plot(Ts, res)
    plt.show()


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


allgraphs()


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
