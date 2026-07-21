import networkx as nx
import numpy as np

def generate_network(n=20, seed=42):
    np.random.seed(seed)
    g = nx.erdos_renyi_graph(n,0.15,seed=seed)
    for node in g.nodes:
        g.nodes[node]['capacity']=np.random.uniform(.5,1.5)
        g.nodes[node]['risk']=np.random.uniform(0,1)
    return g
