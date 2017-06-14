import glob
import sys
import os
sys.path.append('../')
from Features import eigenValues
from Features import nilpotentDeg
from Features import motifsN
from Features import AvaregeDegree
from Features import connectedComponents
from Features import density
from Features import laplacian
from Features import Flow
from Features import betweenness
from Features import smallworld
from Main import CreatingProbabilityGraph

#sys.path.append('C:\Users\Yaala\Desktop\Sadna\NetworksProject\python\data\graphs\allgraphs')

def Test():
	graph_name = glob.glob("../data/graphs/sample/*.dat")
	dictofdictgraphs={}
	#list of dictionaries (samples of graphs)
	for graph in graph_name:
		dictofdictgraphs[graph] = 1

	featureList = [motifsN.motif_n, eigenValues.maxEigenValues]

	for graph in dictofdictgraphs.keys():
		strbeggin='../data/'
		strendfilename='_data'
		str = strbeggin + graph[22: ( len(graph)-4 ) ]+strendfilename
		print str




Test()
