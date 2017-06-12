import glob
import sys
import os
sys.path.append('../')
#from Main import CreatingProbabilityGraph

#sys.path.append('C:\Users\Yaala\Desktop\Sadna\NetworksProject\python\data\graphs\allgraphs')




def Test():
	graph_name = glob.glob("../data/graphs/sample/*.dat")
	for graph in graph_name:
		print graph[23:len(graph)-4]




Test()
