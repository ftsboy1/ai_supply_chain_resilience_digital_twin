import numpy as np

def supplier_failure(graph, node=None):
    if node is None:
        node=np.random.choice(list(graph.nodes))
    graph.nodes[node]['capacity']=0
    return node
