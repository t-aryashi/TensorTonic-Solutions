import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    n=len(x)
    sum=0
    for val in x:
        sum+=val
    mean=sum/n
    sq_sum=0
    for val in x:
        sq_sum+=(val-mean)**2
    var=sq_sum/(n-1)
    standard_deviation=var**0.5
    return {"variance":var,"standard_deviation":standard_deviation}
    pass