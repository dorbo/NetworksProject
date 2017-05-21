import CreatingProbabilityGraph
import sys
sys.path.append('../')
from Features import eigenValues
from Features import nilpotentDeg
from Features import motifsN
from Features import AvaregeDegree
from Features import connectedComponents
import matplotlib.pyplot as plt


def plotF():
	print 'choose graph: 0.insert new 1.sp2004 2.sp2006' #the location of the input file
	choose = float(raw_input())
	if choose != 0:
		if choose == 1:
			graph_name = '..\data\graphs\signaling_pathways_2004.txt'
		elif choose == 2:
			graph_name = '..\data\graphs\signaling_pathways_2006.txt'
	else:
		graph_name = raw_input()

	dictSnapshots = CreatingProbabilityGraph.snapshots(graph_name)

	fig = plt.figure()
	ax1 = fig.add_subplot(1, 1, 1)

	Ts = sorted(dictSnapshots.keys())
	res = []

	for T in Ts:
		res.append(connectedComponents.numOfConnectedComponents(dictSnapshots[T]))
	ax1.clear()
	ax1.plot(Ts, res)
	plt.show()


plotF()
