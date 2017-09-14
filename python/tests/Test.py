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

#sys.path.append('C:\Users\Yaala\Desktop\Sadna\NetworksProject\python\data\graphs\allgraphs')


def Test():
	file_name = 'email-Eu-core-temporal-Dept1.txt'
	Ts = []
	with open(file_name) as f:
		for line in f:
			(v1, v2, time) = line.split()
			Ts.append(float(time))

	dict = {}
	for time in Ts:
		size = 0
		for time2 in Ts:
			if time == time2:
				size += 1
		dict[time] = size

	print dict.values()

Test()
