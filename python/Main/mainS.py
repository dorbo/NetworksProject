import glob
import CreatingProbabilityGraph
import sys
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
# from Features import flow_Sum_Average
# import matplotlib.pyplot as plt

"""
mainS runs at all graphs and canculates all the features,
writes the resuls on text files
"""


def mainS():
	graph_name1 = '..\data\graphs\signaling_pathways_2004.txt'
	graph_name2 = '..\data\graphs\signaling_pathways_2006.txt'
	dictSnapshots1 = CreatingProbabilityGraph.snapshots(graph_name1)
	dictSnapshots2 = CreatingProbabilityGraph.snapshots(graph_name2)

	Ts = sorted(dictSnapshots1.keys())

	res1 = []
	res2 = []
	for T in Ts:
		res1.append(motifsN.motif_n(dictSnapshots1[T], 3))
		res2.append(motifsN.motif_n(dictSnapshots2[T], 3))
	f1 = open('..\data\sp2004\motifs3_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\motifs3_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 1
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(eigenValues.maxEigenValues(dictSnapshots1[T]))
		res2.append(eigenValues.maxEigenValues(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\eig_val_max_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\eig_val_max_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 2
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(eigenValues.minEigenValues(dictSnapshots1[T]))
		res2.append(eigenValues.minEigenValues(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\eig_val_min_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\eig_val_min_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	"""
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(nilpotentDeg.nilpotentDeg(dictSnapshots1[T]))
		res2.append(nilpotentDeg.nilpotentDeg(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\nilp_deg_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\nilp_deg_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	"""

	print 3
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(eigenValues.laplacian_max_eigenValues(dictSnapshots1[T]))
		res2.append(eigenValues.laplacian_max_eigenValues(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\lap_eig_val_max_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\lap_eig_val_max_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 4
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(eigenValues.laplacian_min_eigenvalues(dictSnapshots1[T]))
		res2.append(eigenValues.laplacian_min_eigenvalues(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\lap_eig_val_min_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\lap_eig_val_min_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	"""
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(nilpotentDeg.laplacian_nilpotent_deg(dictSnapshots1[T]))
		res2.append(nilpotentDeg.laplacian_nilpotent_deg(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\lap_nilp_deg_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res])
	f1.close()
	f2 = open('..\data\sp2006\lap_nilp_deg_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	"""

	print 5
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(AvaregeDegree.average_degree(dictSnapshots1[T]))
		res2.append(AvaregeDegree.average_degree(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\avg_deg_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\avg_deg_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 6
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.numOfConnectedComponents(dictSnapshots1[T]))
		res2.append(connectedComponents.numOfConnectedComponents(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\cc_num_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\cc_num_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 7
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.max_size_cc(dictSnapshots1[T]))
		res2.append(connectedComponents.max_size_cc(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\cc_max_size_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\cc_max_size_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 8
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.avg_nodes_in_cc(dictSnapshots1[T]))
		res2.append(connectedComponents.avg_nodes_in_cc(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\cc_avg_nodes_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\cc_avg_nodes_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 9
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.avg_shortest_path_in_cc(dictSnapshots1[T]))
		res2.append(connectedComponents.avg_shortest_path_in_cc(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\cc_avg_shortest_path_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\cc_avg_shortest_path_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 10
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.diameter(dictSnapshots1[T]))
		res2.append(connectedComponents.diameter(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\diameter_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\diameter_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 11
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.avg_clustering(dictSnapshots1[T]))
		res2.append(connectedComponents.avg_clustering(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\avg_clustering_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\avg_clustering_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 12
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.transitivity(dictSnapshots1[T]))
		res2.append(connectedComponents.transitivity(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\transitivity_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\transitivity_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 13
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(density.density(dictSnapshots1[T]))
		res2.append(density.density(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\density_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\density_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 14
	"""
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(laplacian.algebraic_connectivity(dictSnapshots1[T]))
		res2.append(laplacian.algebraic_connectivity(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\algebraic_connectivity_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\algebraic_connectivity_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	"""

	print 15
	"""
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(Flow.MaxFlow(dictSnapshots1[T]))
		res2.append(Flow.MaxFlow(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\max_flow_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\max_flow_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	"""

	print 16
	"""
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(Flow.AverageFlow(dictSnapshots1[T]))
		res2.append(Flow.AverageFlow(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\avg_flow_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\avg_flow_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	"""

	print 17
	"""
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(Flow.FlowSum(dictSnapshots1[T]))
		res2.append(Flow.FlowSum(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\flow_sum_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\flow_sum_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	"""

	print 18
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(AvaregeDegree.degree_centrality(dictSnapshots1[T]))
		res2.append(AvaregeDegree.degree_centrality(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\deg_centrality_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\deg_centrality_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 19
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(betweenness.betweenness(dictSnapshots1[T]))
		res2.append(betweenness.betweenness(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\betweenness_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\betweenness_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 20
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(betweenness.betweenness_normalized(dictSnapshots1[T]))
		res2.append(betweenness.betweenness_normalized(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\betweenness_normalized_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\betweenness_normalized_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 21
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(betweenness.edge_betweenness(dictSnapshots1[T]))
		res2.append(betweenness.edge_betweenness(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\edge_betweenness_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\edge_betweenness_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 22
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(smallworld.smallworld(dictSnapshots1[T]))
		res2.append(smallworld.smallworld(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\smallworld_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\smallworld_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()


def mainall():

	graph_name= glob.glob("C:/Users/Yaala/Desktop/Sadna/NetworksProject/python/data/graphs/allgraphs/*.dat")
	dictList=[]
	#list of graphs
	for graphfile in graph_name:
		dictList.extend(CreatingProbabilityGraph.snapshots(graphfile))

	Ts = sorted((dictList[1]).keys())

	res = []
	for graph in dictList:
		for T in Ts:
			res.append(motifsN.motif_n(dictList[graph][T], 3))
		strbeggin='../data/'
		strend='/motifs3_data.txt'
		str= (strbeggin+ graph_name[1][74:79]+strend)
		f1 = open(str, 'w')
		f1.writelines(['%f ' % num for num in res])
		f1.close()

	print 1
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(eigenValues.maxEigenValues(dictSnapshots1[T]))
		res2.append(eigenValues.maxEigenValues(dictSnapshots2[T]))
	f1 = open('../data/sp2004/eig_val_max_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\eig_val_max_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 2
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(eigenValues.minEigenValues(dictSnapshots1[T]))
		res2.append(eigenValues.minEigenValues(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\eig_val_min_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\eig_val_min_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	"""
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(nilpotentDeg.nilpotentDeg(dictSnapshots1[T]))
		res2.append(nilpotentDeg.nilpotentDeg(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\nilp_deg_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\nilp_deg_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	"""

	print 3
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(eigenValues.laplacian_max_eigenValues(dictSnapshots1[T]))
		res2.append(eigenValues.laplacian_max_eigenValues(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\lap_eig_val_max_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\lap_eig_val_max_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 4
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(eigenValues.laplacian_min_eigenvalues(dictSnapshots1[T]))
		res2.append(eigenValues.laplacian_min_eigenvalues(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\lap_eig_val_min_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\lap_eig_val_min_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	"""
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(nilpotentDeg.laplacian_nilpotent_deg(dictSnapshots1[T]))
		res2.append(nilpotentDeg.laplacian_nilpotent_deg(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\lap_nilp_deg_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res])
	f1.close()
	f2 = open('..\data\sp2006\lap_nilp_deg_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	"""

	print 5
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(AvaregeDegree.average_degree(dictSnapshots1[T]))
		res2.append(AvaregeDegree.average_degree(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\avg_deg_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\avg_deg_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 6
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.numOfConnectedComponents(dictSnapshots1[T]))
		res2.append(connectedComponents.numOfConnectedComponents(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\cc_num_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\cc_num_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 7
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.max_size_cc(dictSnapshots1[T]))
		res2.append(connectedComponents.max_size_cc(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\cc_max_size_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\cc_max_size_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 8
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.avg_nodes_in_cc(dictSnapshots1[T]))
		res2.append(connectedComponents.avg_nodes_in_cc(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\cc_avg_nodes_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\cc_avg_nodes_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 9
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.avg_shortest_path_in_cc(dictSnapshots1[T]))
		res2.append(connectedComponents.avg_shortest_path_in_cc(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\cc_avg_shortest_path_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\cc_avg_shortest_path_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 10
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.diameter(dictSnapshots1[T]))
		res2.append(connectedComponents.diameter(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\diameter_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\diameter_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 11
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.avg_clustering(dictSnapshots1[T]))
		res2.append(connectedComponents.avg_clustering(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\avg_clustering_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\avg_clustering_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 12
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.transitivity(dictSnapshots1[T]))
		res2.append(connectedComponents.transitivity(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\transitivity_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\transitivity_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 13
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(density.density(dictSnapshots1[T]))
		res2.append(density.density(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\density_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\density_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 14
	"""
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(laplacian.algebraic_connectivity(dictSnapshots1[T]))
		res2.append(laplacian.algebraic_connectivity(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\algebraic_connectivity_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\algebraic_connectivity_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	"""

	print 15
	"""
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(Flow.MaxFlow(dictSnapshots1[T]))
		res2.append(Flow.MaxFlow(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\max_flow_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\max_flow_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	"""

	print 16
	"""
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(Flow.AverageFlow(dictSnapshots1[T]))
		res2.append(Flow.AverageFlow(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\avg_flow_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\avg_flow_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	"""

	print 17
	"""
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(Flow.FlowSum(dictSnapshots1[T]))
		res2.append(Flow.FlowSum(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\flow_sum_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\flow_sum_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	"""

	print 18
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(AvaregeDegree.degree_centrality(dictSnapshots1[T]))
		res2.append(AvaregeDegree.degree_centrality(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\deg_centrality_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\deg_centrality_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 19
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(betweenness.betweenness(dictSnapshots1[T]))
		res2.append(betweenness.betweenness(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\betweenness_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\betweenness_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 20
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(betweenness.betweenness_normalized(dictSnapshots1[T]))
		res2.append(betweenness.betweenness_normalized(dictSnapshots2[T]))
	f1 = open(r'..\data\sp2004\betweenness_normalized_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open(r'..\data\sp2006\betweenness_normalized_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 21
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(betweenness.edge_betweenness(dictSnapshots1[T]))
		res2.append(betweenness.edge_betweenness(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\edge_betweenness_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\edge_betweenness_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	print 22
	res1 = []
	res2 = []
	for T in Ts:
		res1.append(smallworld.smallworld(dictSnapshots1[T]))
		res2.append(smallworld.smallworld(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\smallworld_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\smallworld_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()





mainS()

