
import numpy as np

def calculate_error_rate(key1, key2):
    if len(key1) == 0:
        return 0
    errors = np.sum(key1 != key2)
    return errors / len(key1)
