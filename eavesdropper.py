"""
eavesdropper.py — Eavesdropping Detection Analysis
---------------------------------------------------
PURPOSE: Run multiple BB84 trials with and without Eve to prove
         that eavesdropping is statistically detectable.

NOTE: This is still entirely in the QUANTUM KEY GENERATION phase.
      No votes are involved here — only key security analysis.
"""

from bb84 import generate_quantum_key


def run_eavesdropping_analysis(n_trials=30, n_bits=50):
    """
    Run multiple trials with and without Eve.
    
    Without Eve: error rate stays near 0%
    With Eve:    error rate jumps to ~25%
    
    This statistical difference is the proof that BB84 detects
    eavesdropping reliably across many sessions.
    
    Returns:
        avg_no_eve    — average error rate without eavesdropper
        avg_with_eve  — average error rate with eavesdropper
        no_eve_list   — error rate per trial without Eve
        with_eve_list — error rate per trial with Eve
    """
    no_eve_errors   = []
    with_eve_errors = []

    print(f"Running {n_trials} trials to analyse eavesdropping detection...")

    for i in range(n_trials):
        _, _, err_no_eve   = generate_quantum_key(n_bits=n_bits, eve_present=False)
        _, _, err_with_eve = generate_quantum_key(n_bits=n_bits, eve_present=True)

        no_eve_errors.append(err_no_eve)
        with_eve_errors.append(err_with_eve)

        if (i + 1) % 10 == 0:
            print(f"  Completed {i+1}/{n_trials} trials...")

    avg_no_eve   = sum(no_eve_errors)   / len(no_eve_errors)
    avg_with_eve = sum(with_eve_errors) / len(with_eve_errors)

    return avg_no_eve, avg_with_eve, no_eve_errors, with_eve_errors