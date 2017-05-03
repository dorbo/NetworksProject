import networkx as nx


def numOfConnectedComponents(graph):
	cc = nx.strongly_connected_components(graph)
	return len(list(cc))

# max cc GCCCCCCCCCCCCCCCCCCCCCCCCCCCC

def avg_of_nodesnum_in_cc(graph):
	cc = nx.strongly_connected_component_subgraphs(graph)

	sum = 0
	num_of_nodes = 0
	for g in cc:
		num = num_of_nodes(g)
		sum = sum + num*num
		num_of_nodes = num_of_nodes + num

	if num_of_nodes == 0:
		return -1
	else:
		return sum/num_of_nodes


def avg_shortest_path_in_cc(graph):
	cc = nx.strongly_connected_component_subgraphs(graph)
	sum = 0
	num_of_nodes = 0

	for g in cc:
		if nx.number_of_nodes(g) != 1:
			sum = sum + nx.number_of_nodes(g) * nx.average_shortest_path_length(g)
			num_of_nodes = num_of_nodes + nx.number_of_nodes(g)
		else:
			sum = sum + 1
			num_of_nodes = num_of_nodes + 1

	if num_of_nodes == 0:
		return -1
	else:
		return sum/num_of_nodes
