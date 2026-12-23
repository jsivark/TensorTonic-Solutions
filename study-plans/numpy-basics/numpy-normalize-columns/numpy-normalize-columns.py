import numpy as np

def normalize(data: list) -> np.ndarray:
    """
    Returns a float64 matrix standardized independently by column.
    """
    data = np.asarray(data,dtype=np.float64)
    mean = np.mean(data, axis=0)
    std_sum = np.sqrt(np.sum([(data[i]-mean)**2 for i in    range(len(data))], axis=0)/len(data))
    norm = [(data[j]-mean)/(std_sum) for j in range(len(data))]
    return np.asarray(norm)
