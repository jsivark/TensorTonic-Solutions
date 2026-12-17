def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """
    a,b,c,h = np.float64(a),np.float64(b),np.float64(c),np.float64(h)
    d = (a*b)+c
    da = ((((a+h)*b)+c) - d)/h
    db = (((a*(b+h))+c - d))/h
    dc = (((a*b)+(c+h))-d)/h
    return tuple([d,da,db,dc])