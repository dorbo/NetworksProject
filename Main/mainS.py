import CreatingProbabilityGraph
import sys
sys.path.append('../')
from Features import eigenValues
from Features import nilpotentDeg
from Features import motifsN
import matplotlib.pyplot as plt

# test changes 111 fdfdfdfd

def mainS():
	print 'choose graph:'
	graph_name = raw_input() #the location of the input file

	dictSnapshots = CreatingProbabilityGraph.snapshots(graph_name)

	print 'Features:'
	print '1. motifs\n2.eigenValueMax\n3.eigenValueMin\n4.nilpotentDeg\n-1.exit'
	# print 'for Laplacian matrix:'
	# print '5.eigenValueMax\n6.eigenValueMin\n7.nilpotentDeg'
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
		"""
		elif featureNum == 5:
			for T in Ts:
				res.append(eigenValues.laplacian_max_eigenValues(dictSnapshots[T]))
		elif featureNum == 6:
			for T in Ts:
				res.append(eigenValues.laplacian_min_eigenvalues(dictSnapshots[T]))
		elif featureNum == 7:
			for T in Ts:
				res.append(nilpotentDeg.laplacian_nilpotent_deg(dictSnapshots[T]))
		"""

		ax1.clear()
		ax1.plot(Ts, res)
		plt.show()

		print 'Features:'
		print '1. motifs\n2.eigenValueMax\n3.eigenValueMin\n4.nilpotentDeg\n-1.exit'
		# print 'for Laplacian matrix:'
		# print '5.eigenValueMax\n6.eigenValueMin\n7.nilpotentDeg'
		print 'which feature would you like to check? \n (choose a number)'
		featureNum = float(raw_input())

mainS()
