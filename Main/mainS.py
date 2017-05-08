import CreatingProbabilityGraph
import sys
sys.path.append('../')
from Features import eigenValues
from Features import nilpotentDeg
from Features import motifsN
from Features import AvaregeDegree
from Features import connectedComponents
# import matplotlib.pyplot as plt


def mainS(plt=False, data=False):
	print 'choose graph: 0.insert new 1.sp2004 2.sp2006' #the location of the input file
	choose = float(raw_input())
	if choose != 0:
		print 'who are you? d/y'
		per = raw_input()
		if choose == 1:
			if per == 'd':
				graph_name = 'C:\Users\dorbo\Desktop\signaling_pathways_2004.txt'
			else:
				graph_name = 'C:\Users\Yaala\Desktop\Sadna\master\network-analysis-master\Sadna\graphs'
		elif choose == 2:
			if per == 'd':
				graph_name = 'C:\Users\dorbo\Desktop\signaling_pathways_2006.txt'
			else:
				graph_name = ''
	else:
		graph_name = raw_input()

	dictSnapshots = CreatingProbabilityGraph.snapshots(graph_name)

	if plt:
		fig = plt.figure()
		ax1 = fig.add_subplot(1, 1, 1)

	Ts = sorted(dictSnapshots.keys())

	res = []
	for T in Ts:
		res.append(motifsN.motif_n(dictSnapshots[T], 3))
	if data:
		f = open('motifs3_data.txt', 'w')
		f.writelines(['%f ' % num for num in res])
		f.close()

	res = []
	for T in Ts:
		res.append(eigenValues.maxEigenValues(dictSnapshots[T]))
	if data:
		f = open('eig_val_max_data.txt', 'w')
		f.writelines(['%f ' % num for num in res])
		f.close()

	res = []
	for T in Ts:
		res.append(eigenValues.minEigenValues(dictSnapshots[T]))
	if data:
		f = open('eig_val_mix_data.txt', 'w')
		f.writelines(['%f ' % num for num in res])
		f.close()

	"""
	res = []
	for T in Ts:
		res.append(nilpotentDeg.nilpotentDeg(dictSnapshots[T]))
	if data:
		f = open('nilp_deg_data.txt', 'w')
		f.writelines(['%f ' % num for num in res])
		f.close()
	"""

	res = []
	for T in Ts:
		res.append(eigenValues.laplacian_max_eigenValues(dictSnapshots[T]))
		if data:
			f = open('lap_eig_val_max_data.txt', 'w')
			f.writelines(['%f ' % num for num in res])
			f.close()

	res = []
	for T in Ts:
		res.append(eigenValues.laplacian_min_eigenvalues(dictSnapshots[T]))
	if data:
		f = open('lap_eig_val_min_data.txt', 'w')
		f.writelines(['%f ' % num for num in res])
		f.close()

	"""
	res = []
	for T in Ts:
		res.append(nilpotentDeg.laplacian_nilpotent_deg(dictSnapshots[T]))
	if data:
		f = open('lap_nilp_deg_data.txt', 'w')
		f.writelines(['%f ' % num for num in res])
		f.close()
	"""

	res = []
	for T in Ts:
		res.append(AvaregeDegree.average_degree(dictSnapshots[T]))
	if data:
		f = open('avg_deg_data.txt', 'w')
		f.writelines(['%f ' % num for num in res])
		f.close()

	res = []
	for T in Ts:
		res.append(connectedComponents.numOfConnectedComponents(dictSnapshots[T]))
	if data:
		f = open('cc_num_data.txt', 'w')
		f.writelines(['%f ' % num for num in res])
		f.close()

	res = []
	for T in Ts:
		res.append(connectedComponents.max_size_cc(dictSnapshots[T]))
	if data:
		f = open('cc_max_size_data.txt', 'w')
		f.writelines(['%f ' % num for num in res])
		f.close()

	res = []
	for T in Ts:
		res.append(connectedComponents.avg_nodes_in_cc(dictSnapshots[T]))
	if data:
		f = open('cc_avg_nodes_data.txt', 'w')
		f.writelines(['%f ' % num for num in res])
		f.close()

	res = []
	for T in Ts:
		res.append(connectedComponents.avg_shortest_path_in_cc(dictSnapshots[T]))
	if data:
		f = open('cc_avg_shortest_path_data.txt', 'w')
		f.writelines(['%f ' % num for num in res])
		f.close()

	res = []
	for T in Ts:
		res.append(connectedComponents.diameter(dictSnapshots[T]))
	if data:
		f = open('diameter_data.txt', 'w')
		f.writelines(['%f ' % num for num in res])
		f.close()

	res = []
	for T in Ts:
		res.append(connectedComponents.avg_clustering(dictSnapshots[T]))
	if data:
		f = open('avg_clustering_data.txt', 'w')
		f.writelines(['%f ' % num for num in res])
		f.close()

	res = []
	for T in Ts:
		res.append(connectedComponents.transitivity(dictSnapshots[T]))
	if data:
		f = open('transitivity_data.txt', 'w')
		f.writelines(['%f ' % num for num in res])
		f.close()

	if plt:
		ax1.clear()
		ax1.plot(Ts, res)
		plt.show()


mainS(False, True)
