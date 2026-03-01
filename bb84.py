"""
bb84.py — Quantum Key Distribution using BB84 Protocol
-------------------------------------------------------
PURPOSE: Generate a shared secret key between Voter (Alice) and
         Election Server (Bob) using quantum physics.

NOTE: The QUANTUM part is ONLY this file — key generation.
      The vote itself is classical data encrypted using that key.
      This is "Quantum Key Distribution for Secure Vote Transmission"
      not "Quantum Voting".
"""

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

simulator = AerSimulator()


def encode_qubit(bit, basis):
    """
    Encode a single qubit (photon) with a bit value and basis.
    
    basis 0 = rectilinear (+) — like vertical/horizontal polarization
    basis 1 = diagonal (×)    — like diagonal polarization
    
    This is the QUANTUM step — Alice sends light particles to Bob.
    """
    qc = QuantumCircuit(1, 1)

    if bit == 1:
        qc.x(0)       # Flip to |1>

    if basis == 1:
        qc.h(0)       # Apply Hadamard for diagonal basis

    return qc


def measure_qubit(qc, basis):
    """
    Bob measures the incoming qubit in his randomly chosen basis.
    
    If Bob's basis matches Alice's — he gets the correct bit.
    If Bob's basis doesn't match  — he gets a random result (useless).
    
    This mismatch on wrong basis is what makes eavesdropping detectable.
    """
    if basis == 1:
        qc.h(0)       # Rotate back before measuring

    qc.measure(0, 0)
    return qc


def generate_quantum_key(n_bits=20, eve_present=False):
    """
    Full BB84 key generation protocol.
    
    This function generates a shared secret key between Alice (voter)
    and Bob (election server) without ever transmitting the key itself.
    
    Steps:
    1. Alice generates random bits and bases
    2. Alice encodes qubits and sends to Bob
    3. Eve intercepts if present (introduces errors)
    4. Bob measures in random bases
    5. Alice and Bob compare bases (sifting)
    6. Matching positions become the secret key
    7. Error rate is checked to detect eavesdropping
    
    Returns:
        alice_key  — secret key on Alice's side (voter)
        bob_key    — secret key on Bob's side (server)
        error_rate — if > 0.25, eavesdropping detected
    """

    # --- Alice generates random bits and measurement bases ---
    alice_bits  = np.random.randint(0, 2, n_bits)
    alice_bases = np.random.randint(0, 2, n_bits)

    # --- Bob generates his own random measurement bases ---
    bob_bases   = np.random.randint(0, 2, n_bits)

    bob_results = []

    for i in range(n_bits):

        # Alice encodes her bit as a qubit (light particle)
        qc = encode_qubit(alice_bits[i], alice_bases[i])

        # --- Eve intercepts (if eavesdropper is present) ---
        if eve_present:
            eve_basis = np.random.randint(0, 2)
            qc = measure_qubit(qc, eve_basis)

            # Eve gets a result but disturbs the qubit
            eve_result = int(
                simulator.run(qc, shots=1, memory=True)
                .result().get_memory()[0]
            )
            # Eve re-encodes and forwards — but damage is done
            qc = encode_qubit(eve_result, eve_basis)

        # Bob measures the qubit in his chosen basis
        qc = measure_qubit(qc, bob_bases[i])

        result = simulator.run(qc, shots=1, memory=True).result()
        bit    = int(result.get_memory()[0])
        bob_results.append(bit)

    bob_results = np.array(bob_results)

    # --- Sifting: Keep only positions where bases matched ---
    # Alice and Bob compare bases over public internet (not the bits)
    matching  = alice_bases == bob_bases
    alice_key = alice_bits[matching]
    bob_key   = bob_results[matching]

    # --- Error rate: how many matching-basis bits still differ ---
    # In a clean channel: near 0%
    # With Eve present:   ~25% (she guesses wrong basis half the time)
    if len(alice_key) == 0:
        return [], [], 0.0

    errors     = np.sum(alice_key != bob_key)
    error_rate = errors / len(alice_key)

    return alice_key.tolist(), bob_key.tolist(), error_rate