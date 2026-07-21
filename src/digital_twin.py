import numpy as np

def simulate(graph, steps=10):
    history=[]
    for _ in range(steps):
        risk=np.mean([graph.nodes[n]['risk'] for n in graph.nodes])
        capacity=np.mean([graph.nodes[n]['capacity'] for n in graph.nodes])
        history.append({'risk':risk,'capacity':capacity})
    return history
