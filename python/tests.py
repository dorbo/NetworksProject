import matplotlib.pyplot as plt
import numpy as np
import networkx as nx
import random

a = [random.uniform(0, 1) for _ in xrange(5)]
f = open('test.txt', 'w')
f.writelines(['%f ' % num for num in a])
f.close()

print 'done'
