from src.network_generator import generate_network
from src.disruption_generator import supplier_failure
from src.digital_twin import simulate
from src.resilience_index import resilience_score

g=generate_network()
f=supplier_failure(g)
h=simulate(g)
print('failed_supplier:',f)
print('resilience:',resilience_score(h))
