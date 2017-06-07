import glob
import sys

sys.path.append('../')
from Main import CreatingProbabilityGraph

#sys.path.append('C:\Users\Yaala\Desktop\Sadna\NetworksProject\python\data\graphs\allgraphs')




def Test():

    graph_name= glob.glob("C:/Users/Yaala/Desktop/Sadna/NetworksProject/python/data/graphs/allgraphs/*.dat")
    dictSnapshots1 = CreatingProbabilityGraph.snapshots(graph_name)




    return

Test()