import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    rows=len(A)
    cols=len(A[0])
    T=[[0]*rows for _ in range(cols)]
    for i,row in enumerate(A):
        for j,val in enumerate(row):
            T[j][i]=val
    return T
    pass
