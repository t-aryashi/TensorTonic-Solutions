import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    exp=0
    n=len(x)
    for i,val in enumerate(x):
        exp+=val*p[i]
    return exp
    pass