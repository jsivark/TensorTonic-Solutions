import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    """
    Returns the value at x, the value at x plus h, and the estimated slope.
    """
    
    c = np.asarray(coefficients, dtype=np.float64)
    x = np.float64(x)
    h = np.float64(h)
    
    powers = np.arange(len(c), dtype=np.float64)
    fx = np.sum(c*(x**powers))
    fxh = np.sum(c*((x+h)**powers))
    slope = (fxh - fx)/h
    
    return tuple([fx,fxh,slope])