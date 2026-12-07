import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    n=len(x)
    pmf=[0]*n
    mean=p
    for i,val in enumerate(x):
        if val==0:
            pmf[i]=1-mean
        else:
            pmf[i]=mean
    var=mean*(1-mean)
    return {"pmf":pmf,"mean":mean,"variance":var}
    pass