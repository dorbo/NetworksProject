import glob
import CreatingProbabilityGraph
import SnapshotsByBinsSize
# import CreatingProbabilityGraph2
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
from Features import Degrees
# from Features import flow_Sum_Average
# import matplotlib.pyplot as plt

"""
mainS runs at all graphs and calculates all the features,
writes the results in .txt files
"""


def mainS():
	graph_name1 = '..\data\graphs\DepData\Dept1.txt'
	graph_name2 = '..\data\graphs\Dept2.txt'
	graph_name3 = '..\data\graphs\Dept3.txt'
	dictSnapshots1 = CreatingProbabilityGraph.snapshots(graph_name1)
	dictSnapshots2 = CreatingProbabilityGraph.snapshots(graph_name2)
	dictSnapshots3 = CreatingProbabilityGraph.snapshots(graph_name3)

	Ts = sorted(dictSnapshots1.keys())

	res1 = []
	res2 = []
	res3 = []

	for T in Ts:
		res1.append(motifsN.motif_n(dictSnapshots1[T], 3))
		res2.append(motifsN.motif_n(dictSnapshots2[T], 3))
		res3.append(motifsN.motif_n(dictSnapshots3[T], 3))

	f1 = open('..\data\Dept1\motifs3_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\motifs3_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\motifs3_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	print 1
	res1 = []
	res2 = []
	res3 = []
	for T in Ts:
		res1.append(eigenValues.maxEigenValues(dictSnapshots1[T]))
		res2.append(eigenValues.maxEigenValues(dictSnapshots2[T]))
		res3.append(eigenValues.maxEigenValues(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\eig_val_max_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\eig_val_max_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\eig_val_max_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	print 2
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(eigenValues.minEigenValues(dictSnapshots1[T]))
		res2.append(eigenValues.minEigenValues(dictSnapshots2[T]))
		res3.append(eigenValues.minEigenValues(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\eig_val_min_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\eig_val_min_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\eig_val_min_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	"""
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(nilpotentDeg.nilpotentDeg(dictSnapshots1[T]))
		res2.append(nilpotentDeg.nilpotentDeg(dictSnapshots2[T]))
		res3.append(nilpotentDeg.nilpotentDeg(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\nilp_deg_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\nilp_deg_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\nilp_deg_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()
	"""

	print 3
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(eigenValues.laplacian_max_eigenValues(dictSnapshots1[T]))
		res2.append(eigenValues.laplacian_max_eigenValues(dictSnapshots2[T]))
		res3.append(eigenValues.laplacian_max_eigenValues(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\lap_eig_val_max_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\lap_eig_val_max_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\lap_eig_val_max_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	print 4
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(eigenValues.laplacian_min_eigenvalues(dictSnapshots1[T]))
		res2.append(eigenValues.laplacian_min_eigenvalues(dictSnapshots2[T]))
		res3.append(eigenValues.laplacian_min_eigenvalues(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\lap_eig_val_min_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\lap_eig_val_min_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\lap_eig_val_min_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	"""
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(nilpotentDeg.laplacian_nilpotent_deg(dictSnapshots1[T]))
		res2.append(nilpotentDeg.laplacian_nilpotent_deg(dictSnapshots2[T]))
		res3.append(nilpotentDeg.laplacian_nilpotent_deg(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\lap_nilp_deg_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res])f1.close()
	f2 = open('..\data\Dept2\lap_nilp_deg_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\lap_nilp_deg_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()
	"""

	print 5
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(AvaregeDegree.average_degree(dictSnapshots1[T]))
		res2.append(AvaregeDegree.average_degree(dictSnapshots2[T]))
		res3.append(AvaregeDegree.average_degree(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\avg_deg_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\avg_deg_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\avg_deg_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	print 6
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(connectedComponents.numOfConnectedComponents(dictSnapshots1[T]))
		res2.append(connectedComponents.numOfConnectedComponents(dictSnapshots2[T]))
		res1.append(connectedComponents.numOfConnectedComponents(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\cc_num_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\cc_num_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\cc_num_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()


	print 7
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(connectedComponents.max_size_cc(dictSnapshots1[T]))
		res2.append(connectedComponents.max_size_cc(dictSnapshots2[T]))
		res3.append(connectedComponents.max_size_cc(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\cc_max_size_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\cc_max_size_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\cc_max_size_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()


	print 8
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(connectedComponents.avg_nodes_in_cc(dictSnapshots1[T]))
		res2.append(connectedComponents.avg_nodes_in_cc(dictSnapshots2[T]))
		res3.append(connectedComponents.avg_nodes_in_cc(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\cc_avg_nodes_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\cc_avg_nodes_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\cc_avg_nodes_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	print 9
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(connectedComponents.avg_shortest_path_in_cc(dictSnapshots1[T]))
		res2.append(connectedComponents.avg_shortest_path_in_cc(dictSnapshots2[T]))
		res3.append(connectedComponents.avg_shortest_path_in_cc(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\cc_avg_shortest_path_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\cc_avg_shortest_path_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\cc_avg_shortest_path_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	print 10
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(connectedComponents.diameter(dictSnapshots1[T]))
		res2.append(connectedComponents.diameter(dictSnapshots2[T]))
		res3.append(connectedComponents.diameter(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\diameter_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\diameter_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\diameter_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	print 11
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(connectedComponents.avg_clustering(dictSnapshots1[T]))
		res2.append(connectedComponents.avg_clustering(dictSnapshots2[T]))
	f1 = open('..\data\Dept1\avg_clustering_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\avg_clustering_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\avg_clustering_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	print 12
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(connectedComponents.transitivity(dictSnapshots1[T]))
		res2.append(connectedComponents.transitivity(dictSnapshots2[T]))
		res3.append(connectedComponents.transitivity(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\transitivity_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\transitivity_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\transitivity_data_2.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	print 13
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(density.density(dictSnapshots1[T]))
		res2.append(density.density(dictSnapshots2[T]))
		res3.append(density.density(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\density_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\density_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\density_data_.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	print 14
	"""
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(laplacian.algebraic_connectivity(dictSnapshots1[T]))
		res2.append(laplacian.algebraic_connectivity(dictSnapshots2[T]))
		res3.append(laplacian.algebraic_connectivity(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\algebraic_connectivity_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\algebraic_connectivity_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept2\algebraic_connectivity_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()
	"""

	print 15
	"""
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(Flow.MaxFlow(dictSnapshots1[T]))
		res2.append(Flow.MaxFlow(dictSnapshots2[T]))
		res3.append(Flow.MaxFlow(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\max_flow_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\max_flow_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\max_flow_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()
	"""

	print 16
	"""
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(Flow.AverageFlow(dictSnapshots1[T]))
		res2.append(Flow.AverageFlow(dictSnapshots2[T]))
		res3.append(Flow.AverageFlow(dictSnapshots3[T]))
	f1 = open('..\data\Dept1\avg_flow_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\avg_flow_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\avg_flow_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()
	"""

	print 17
	"""
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(Flow.FlowSum(dictSnapshots1[T]))
		res2.append(Flow.FlowSum(dictSnapshots2[T]))
		res3.append(Flow.FlowSum(dictSnapshots3[T]))

	f1 = open('..\data\Dept1\flow_sum_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\flow_sum_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\flow_sum_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()
	"""

	print 18
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(AvaregeDegree.degree_centrality(dictSnapshots1[T]))
		res2.append(AvaregeDegree.degree_centrality(dictSnapshots2[T]))
		res3.append(AvaregeDegree.degree_centrality(dictSnapshots3[T]))

	f1 = open('..\data\Dept1\deg_centrality_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\deg_centrality_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\deg_centrality_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	print 19
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(betweenness.betweenness(dictSnapshots1[T]))
		res2.append(betweenness.betweenness(dictSnapshots2[T]))
		res3.append(betweenness.betweenness(dictSnapshots3[T]))

	f1 = open('..\data\Dept1\betweenness_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\betweenness_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\betweenness_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	print 20
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(betweenness.betweenness_normalized(dictSnapshots1[T]))
		res2.append(betweenness.betweenness_normalized(dictSnapshots2[T]))
		res3.append(betweenness.betweenness_normalized(dictSnapshots3[T]))

	f1 = open('..\data\Dept1\betweenness_normalized_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\betweenness_normalized_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\betweenness_normalized_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	print 21
	res1 = []
	res2 = []
	res3=[]
	for T in Ts:
		res1.append(betweenness.edge_betweenness(dictSnapshots1[T]))
		res2.append(betweenness.edge_betweenness(dictSnapshots2[T]))
		res3.append(betweenness.edge_betweenness(dictSnapshots3[T]))

	f1 = open('..\data\Dept1\edge_betweenness_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\edge_betweenness_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\edge_betweenness_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()

	print 22
	res1 = []
	res2 = []
	res3 = []
	for T in Ts:
		res1.append(smallworld.smallworld(dictSnapshots1[T]))
		res2.append(smallworld.smallworld(dictSnapshots2[T]))
		res3.append(smallworld.smallworld(dictSnapshots3[T]))

	f1 = open('..\data\Dept1\smallworld_data_1.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\Dept2\smallworld_data_2.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()
	f3 = open('..\data\Dept3\smallworld_data_3.txt', 'w')
	f3.writelines(['%f ' % num for num in res3])
	f3.close()


def main_all_graphs():
	strbeggin = '../data/'
	strendfilename = '_data'


	# features to calculate
	featuresList = [motifsN.motif_n, eigenValues.maxEigenValues,
					eigenValues.laplacian_max_eigenValues,
					AvaregeDegree.average_degree, connectedComponents.numOfConnectedComponents,
					connectedComponents.max_size_cc, connectedComponents.avg_nodes_in_cc,
					connectedComponents.avg_shortest_path_in_cc, connectedComponents.diameter,
					connectedComponents.avg_clustering, connectedComponents.transitivity, density.density,
					AvaregeDegree.degree_centrality, betweenness.betweenness, betweenness.betweenness_normalized,
					betweenness.edge_betweenness, smallworld.smallworld, Degrees.max_out_deg,
					Degrees.avg_out_deg, Degrees.std_out_deg, Degrees.distance_from_max_out_deg]

	# featuresList = [eigenValues.laplacian_min_eigenvalues, eigenValues.minEigenValues]

	# reading all graph names from the data/graphs folder
	graph_names = glob.glob("../data/graphs/*.txt")

	# correcting the dir of the graphs - \ /
	for i in range(0, len(graph_names)):
		graph_names[i] = graph_names[i].replace('\\', '/')

	for graph in graph_names:
		# creating probability graph & snapshots
		graph_snapshots = CreatingProbabilityGraph.snapshots(graph)
		str = strbeggin + graph[22:(len(graph)-4)] + strendfilename
		print str
		# creating folder if not exist
		try:
			os.makedirs(str)
		except OSError:
			pass

		Ts = sorted(graph_snapshots.keys())
		for feature in featuresList:
			str = strbeggin + graph[22:(len(graph)-4)] + strendfilename

			res = []
			for T in Ts:
				res.append(feature(graph_snapshots[T]))

			str = str + '/' + feature.__name__ + '_data.txt'

			f = open(str, 'w')
			f.writelines(['%f ' % num for num in res])
			f.close()


def main_DepData_graphs():
	bins = range(1000, 1000999, 2000)
	# features to calculate
	featuresList = [motifsN.motif_n, eigenValues.maxEigenValues,
					eigenValues.laplacian_max_eigenValues,
					AvaregeDegree.average_degree, connectedComponents.numOfConnectedComponents,
					connectedComponents.max_size_cc, connectedComponents.avg_nodes_in_cc,
					connectedComponents.avg_shortest_path_in_cc, connectedComponents.diameter,
					connectedComponents.avg_clustering, connectedComponents.transitivity, density.density,
					AvaregeDegree.degree_centrality, betweenness.betweenness, betweenness.betweenness_normalized,
					betweenness.edge_betweenness, smallworld.smallworld, Degrees.max_out_deg,
					Degrees.avg_out_deg, Degrees.std_out_deg, Degrees.distance_from_max_out_deg]

	# featuresList = [eigenValues.laplacian_min_eigenvalues, eigenValues.minEigenValues]

	for bins_size in bins:
		strbeggin = '../data/bins_size_' + str(bins_size) + '_data/'
		strendfilename = '_data'

		# reading all graph names from the data/graphs folder
		graph_names = glob.glob("../data/graphs/DepData/*.txt")

		# correcting the dir of the graphs - \ /
		for i in range(0, len(graph_names)):
			graph_names[i] = graph_names[i].replace('\\', '/')

		for graph in graph_names:
			# creating probability graph & snapshots
			graph_snapshots = SnapshotsByBinsSize.snapshots(graph, bins_size)
			fullstr = strbeggin + graph[22:(len(graph)-4)] + strendfilename

			# creating folder if not exist
			try:
				os.makedirs(fullstr)
			except OSError:
				pass

			Ts = sorted(graph_snapshots.keys())
			for feature in featuresList:
				fullstr = strbeggin + graph[22:(len(graph)-4)] + strendfilename

				res = []
				for T in Ts:
					res.append(feature(graph_snapshots[T]))

				fullstr = fullstr + '/' + feature.__name__ + '_data.txt'

				f = open(fullstr, 'w')
				f.writelines(['%f ' % num for num in res])
				f.close()

main_all_graphs()
