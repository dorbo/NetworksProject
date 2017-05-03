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
	print 'choose graph:'
	graph_name = raw_input() #the location of the input file

	dictSnapshots = CreatingProbabilityGraph.snapshots(graph_name)

	print 'Features:'
	print '1. motifs\n2. eigenValueMax\n3. eigenValueMin\n4. nilpotentDeg\n'
	print 'for Laplacian matrix:'
	print '5. eigenValueMax\n6. eigenValueMin\n7. nilpotentDeg\n'
	print '8. average degree\n9. num of cc\n10.avg of nodes num in cc\n 11.avg shortest path in cc'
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
				res.append(connectedComponents.avg_of_nodesnum_in_cc(dictSnapshots[T]))
		elif featureNum == 11:
			for T in Ts:
				res.append(connectedComponents.avg_shortest_path_in_cc(dictSnapshots[T]))

		ax1.clear()
		ax1.plot(Ts, res)
		plt.show()

		print 'Features:'
		print '1. motifs\n2.eigenValueMax\n3.eigenValueMin\n4.nilpotentDeg'
		print 'for Laplacian matrix:'
		print '5.eigenValueMax\n6.eigenValueMin\n7.nilpotentDeg'
		print '\n-1.exit'
		print '8. average degree\n9. num of cc\n10.avg of nodes num in cc\n 11.avg shortest path in cc'
		print 'which feature would you like to check? \n (choose a number)'

		featureNum = float(raw_input())

mainS()
