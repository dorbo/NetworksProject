from matplotlib import pyplot as plt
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
import math
#sys.path.append('C:\Users\Yaala\Desktop\Sadna\NetworksProject\python\data\graphs\allgraphs')


def Test():
	bins = [1000, 10000, 1000000]
	file_name = 'email-Eu-core-temporal-Dept1.txt'

	sizes = {}

	for n in range(math.floor(45506334 / bin)):
		sizes[bin][n] = 0
	Ts = []
	with open(file_name) as f:
		for bin in bins:
			sizes[bin] = {}
			for line in f:
				(v1, v2, time) = line.split()
				for n in range(math.floor(45506334/bin)):
						if n*bin <= float(time) and float(time) < (n+1) * bin:
							sizes[bin][n] += 1
							# Ts.append(float(time))
	print sizes

	for bin in bins:
		print sizes[bin]



# Test()

for x in range(10):
	print 'x = ', x
	for y in range(10):
		print 'y = ', y
		if y == 2:
			break
