import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    n=len(X)
    d=len(X[0])
    mean=[0]*d
    for row in X:
        for i,val in enumerate(row):
            mean[i]+=val
    for i in range(d):
        mean[i]=mean[i]/n
    Xc=[[0]*d for _ in range(n)]
    for i,row in enumerate(X):
        for j,val in enumerate(row):
            Xc[i][j]=val-mean[j]
    Xc=np.asarray(Xc,dtype=float)
    XcT=Xc.T
    Cov=XcT@Xc
    for i,row in enumerate(Cov):
        for j,val in enumerate(row):
            Cov[i][j]/=(n-1)
    return Cov