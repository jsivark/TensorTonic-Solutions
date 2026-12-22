import numpy as np

def row_summary(data: list, threshold: float) -> np.ndarray:
    """
    Returns a float64 array of shape (3, m, n): mask, any-row, all-row.
    """
    data = np.asarray(data, dtype= np.float64)
    mask = data > threshold
    mask_any = np.any(mask ,axis=1, keepdims=True)
    mask_all = np.all(mask, axis=1, keepdims=True)
    return np.stack([mask, data*mask_any, data*mask_all])