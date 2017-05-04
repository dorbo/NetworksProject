import CreatingProbabilityGraph
import sys
sys.path.append('../')
from Features import eigenValues
from Features import nilpotentDeg
from Features import motifsN
from Features import AvaregeDegree
from Features import connectedComponents
import matplotlib.pyplot as plt


def mainS():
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

	print 'Features:'
	print '1. motifs\n2. eigenValueMax\n3. eigenValueMin\n4. nilpotentDeg\n'
	print 'for Laplacian matrix:'
	print '5. eigenValueMax\n6. eigenValueMin\n7. nilpotentDeg\n'
	print '8. average degree\n9. num of cc\n10. max size cc\n11.avg of nodes num in cc\n12.avg shortest path in cc'
	print '13. diameter\n14. avg clustering\n15. transitivity'
	print '-1.exit'
	print 'which feature would you like to check?\n(choose a number)'
	featureNum = float(raw_input())

	while featureNum != -1:
		fig = plt.figure()
		ax1 = fig.add_subplot(1, 1, 1)
		Ts = sorted(dictSnapshots.keys())
		res = []
		if featureNum == 1:
			print 'insert size of motif'
			n = input()
			for T in Ts:
				res.append(motifsN. motif_n(dictSnapshots[T], n))
		elif featureNum == 2:
			for T in Ts:
				res.append(eigenValues.maxEigenValues(dictSnapshots[T]))
		elif featureNum == 3:
			for T in Ts:
				res.append(eigenValues.minEigenValues(dictSnapshots[T]))
		elif featureNum == 4:
			for T in Ts:
				res.append(nilpotentDeg.nilpotentDeg(dictSnapshots[T]))
		elif featureNum == 5:
			for T in Ts:
				res.append(eigenValues.laplacian_max_eigenValues(dictSnapshots[T]))
		elif featureNum == 6:
			for T in Ts:
				res.append(eigenValues.laplacian_min_eigenvalues(dictSnapshots[T]))
		elif featureNum == 7:
			for T in Ts:
				res.append(nilpotentDeg.laplacian_nilpotent_deg(dictSnapshots[T]))
		elif featureNum == 8:
			for T in Ts:
				res.append(AvaregeDegree.average_degree(dictSnapshots[T]))
		elif featureNum == 9:
			for T in Ts:
				res.append(connectedComponents.numOfConnectedComponents(dictSnapshots[T]))
		elif featureNum == 10:
			for T in Ts:
				res.append(connectedComponents.max_size_cc(dictSnapshots[T]))
		elif featureNum == 11:
			for T in Ts:
				res.append(connectedComponents.avg_of_nodesnum_in_cc(dictSnapshots[T]))
		elif featureNum == 12:
			for T in Ts:
				res.append(connectedComponents.avg_shortest_path_in_cc(dictSnapshots[T]))
		elif featureNum == 13:
			for T in Ts:
				res.append(connectedComponents.diameter(dictSnapshots[T]))
		elif featureNum == 14:
			for T in Ts:
				res.append(connectedComponents.avg_clustering(dictSnapshots[T]))
		elif featureNum == 15:
			for T in Ts:
				res.append(connectedComponents.transitivity(dictSnapshots[T]))


		ax1.clear()
		ax1.plot(Ts, res)
		plt.show()

		f = open('data.txt', 'w')
		f.write(str(res))
		f.close()

		print 'Features:'
		print '1. motifs\n2. eigenValueMax\n3. eigenValueMin\n4. nilpotentDeg\n'
		print 'for Laplacian matrix:'
		print '5. eigenValueMax\n6. eigenValueMin\n7. nilpotentDeg\n'
		print '8. average degree\n9. num of cc\n10. max size cc\n11.avg of nodes num in cc\n12.avg shortest path in cc'
		print '13. diameter\n14.avg clustering\n15. transitivity'
		print '-1.exit'
		print 'which feature would you like to check?\n(choose a number)'
		featureNum = float(raw_input())


mainS()
