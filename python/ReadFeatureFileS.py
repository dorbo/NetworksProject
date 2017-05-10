import random

class Edge:
    def _init_(self, source, target, weight=1):
        self.source=source
        self.target=target
        self.switch=False
        self.weight=weight
        self.pi=random.uniform(0,1)
    def SetSwitch(on):
        switch=on

def fileToList_edges(fPath):
    """
    returns a dictionary,
    input: vertice
    output: list of edges (class of edges)
    """
    dict = {}
    with open(fPath) as f:
        for line in f:
            line = line.rstrip()
            lst = []
            splitted = line.split(',')
            if len(splitted) > 2:
                e = Edge(float(splitted[0]), float(splitted[1]), splitted[2])
            else:
                e = Edge(float(splitted[0]), float(splitted[1]))
            if dict.get(splitted[0])==None:
                dict[splitted[0]]=[e]
            else:
                dict[splitted[0]].append(e)
    return dict


def fileToMap_vertices(fPath):
    dict = {}
    with open(fPath) as f:
        for line in f:
            line = line.rstrip()
            lst = []
            splitted = line.split(',')
            for i in range(len(splitted)):
                if i > 0:
                    lst.append(float(splitted[i]))
            dict[splitted[0]] = lst
    return dict

def fileToMap_edges(fPath):
    dict = {}
    with open(fPath) as f:
        for line in f:
            line = line.rstrip()
            lst = []
            splitted = line.split(',')
            for i in range(len(splitted)):
                if i > 1:
                    lst.append(float(splitted[i]))
            dict[splitted[0]+','+splitted[1]] = lst
    return dict

def fileToMap_ReversedVertices(fPath):
    dict = {}
    with open(fPath) as f:
        for line in f:
            line = line.rstrip()
            lst = []
            splitted = line.split(',')
            temp = splitted[0]
            splitted[0] = splitted[1]
            splitted[1] = temp
            for i in range(len(splitted)):
                if i > 0:
                    lst.append(float(splitted[i]))
            dict[splitted[0]] = lst
    return dict