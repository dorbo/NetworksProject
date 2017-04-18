import Main.CreatingProbabilityGraph
import Features.eigenValues
import Features.nilpotentDeg
import Features.motifsN
import matplotlib.pyplot as plt


def mainS():
	print 'choose graph: \n'
	graph_name = raw_input()

	print 'how many snapshots?\n'
	numOfSnapshots = raw_input()

	dictSnapshots = Main.CreatingProbabilityGraph.snapshots(file, numOfSnapshots)

	print 'features:\n'
	print '1. motifs\n2.eigenValueMax\n3.eigenValueMin\n4.nilpotentDeg\n-1.exit'
	print 'which feature would you like to check? \n (choose a number)'
	featureNum = float(raw_input())

	fig = plt.figure()
	ax1 = fig.add_subplot(1, 1, 1)

	while(featureNum != -1):
		ax1.clear()
		Ts = dictSnapshots.keys()
		res = []
		if featureNum == 1:
			for T in Ts:
				res.append(Features.motifsN. motifN(dictSnapshots[T]))
		elif featureNum == 2:
			for T in Ts:
				res.append(Features.eigenValues.maxEiegenValues(dictSnapshots[T]))
		elif featureNum == 3:
			for T in Ts:
				res.append(Features.eigenValues.minEiegenValues(dictSnapshots[T]))
		elif featureNum == 4:
			for T in Ts:
				res.append(Features.nilpotentDeg.nilpotentDeg(dictSnapshots[T]))

		ax1.plot(Ts, res)
		plt.show()

		print 'features:\n'
		print '1. motifs\n2.eigenValueMax\n3.eigenValueMin\n4.nilpotentDeg\n-1.exit'
		print 'which feature would you like to check? \n (choose a number)'
		featureNum = float(raw_input())
