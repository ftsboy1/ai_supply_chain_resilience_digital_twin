from src.network_generator import generate_network

def test_graph():
    assert len(generate_network())>0
