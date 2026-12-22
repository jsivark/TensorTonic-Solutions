import numpy as np

def pairwise_diff(a: list) -> np.ndarray:
    """
    Returns an (n, n) float64 array of signed pairwise differences.
    """
    data = np.asarray(a,dtype=np.float64)
    diff = data[:,None] - data[None,:]
    return diff