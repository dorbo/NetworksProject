import glob
import sys

#sys.path.append('../')
#from Main import CreatingProbabilityGraph

#sys.path.append('C:\Users\Yaala\Desktop\Sadna\NetworksProject\python\data\graphs\allgraphs')




def Test():

	graph_name= glob.glob("C:/Users/Yaala/Desktop/Sadna/NetworksProject/python/data/graphs/allgraphs/*.dat")
	print graph_name[1]
	strbeggin='..\data\\'
	strend='\motifs3_data_2004.txt'
	print (strbeggin+ graph_name[1][74:79]+strend)

	strbeggin='C:/Users/Yaala/Desktop/Sadna/NetworksProject/test'
	strend='/filename.txt'
	str= (strbeggin+strend)
	f1 = open('C:/Users/Yaala/Desktop/Sadna/NetworksProject/test/filename.txt', 'w')
	f1.writelines('good!')
	f1.close()


	return

Test()