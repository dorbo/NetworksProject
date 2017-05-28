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
from Features import flow_Sum_Average
import matplotlib.pyplot as plt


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

	res1 = []
	res2 = []
	for T in Ts:
		res1.append(eigenValues.minEigenValues(dictSnapshots1[T]))
		res2.append(eigenValues.minEigenValues(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\eig_val_mix_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\eig_val_mix_data_2006.txt', 'w')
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

	res1 = []
	res2 = []
	for T in Ts:
		res1.append(AvaregeDegree.average_degree(dictSnapshots1[T]))
		res2.append(AvaregeDegree.average_degree(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\avg_deg_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\avg_deg_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.numOfConnectedComponents(dictSnapshots1[T]))
		res2.append(connectedComponents.numOfConnectedComponents(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\cc_num_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2004\cc_num_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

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

	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.avg_clustering(dictSnapshots1[T]))
		res2.append(connectedComponents.avg_clustering(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\avg_clustering_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\avg_clustering_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	res1 = []
	res2 = []
	for T in Ts:
		res1.append(connectedComponents.transitivity(dictSnapshots1[T]))
		res2.append(connectedComponents.transitivity(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\transitivity_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\transitivity_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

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

	res1 = []
	res2 = []
	for T in Ts:
		res1.append(laplacian.algebraic_connectivity(dictSnapshots1[T]))
		res2.append(laplacian.algebraic_connectivity(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\algebraic_connectivity_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\algebraic_connectivity_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	res1 = []
	res2 = []
	for T in Ts:
		res1.append(flow_Sum_Average.FlowAverage(dictSnapshots1[T]))
		res2.append(flow_Sum_Average.FlowAverage(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\flow_avg_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\flow_avg_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	res1 = []
	res2 = []
	for T in Ts:
		res1.append(flow_Sum_Average.FlowSum(dictSnapshots1[T]))
		res2.append(flow_Sum_Average.FlowSum(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\flow_sum_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\flow_sum_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	res1 = []
	res2 = []
	for T in Ts:
		res1.append(Flow.FlowSum(dictSnapshots1[T]))
		res2.append(flow_Sum_Average.FlowSum(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\flow_sum_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\flow_sum_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()

	res1 = []
	res2 = []
	for T in Ts:
		res1.append(flow_Sum_Average.FlowSum(dictSnapshots1[T]))
		res2.append(flow_Sum_Average.FlowSum(dictSnapshots2[T]))
	f1 = open('..\data\sp2004\flow_sum_data_2004.txt', 'w')
	f1.writelines(['%f ' % num for num in res1])
	f1.close()
	f2 = open('..\data\sp2006\flow_sum_data_2006.txt', 'w')
	f2.writelines(['%f ' % num for num in res2])
	f2.close()


mainS(False, True)
