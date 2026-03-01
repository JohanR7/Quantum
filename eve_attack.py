
import numpy as np
from bb84 import measure_qubits, encode_qubits

def eve_intercept(circuits):
    eve_bases = np.random.randint(2, size=len(circuits))
    eve_results = measure_qubits(circuits, eve_bases)
    new_circuits = encode_qubits(eve_results, eve_bases)
    return new_circuits
