from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    n=len(x)
    sum=0
    for val in x:
        sum+=val
    mean=sum/n
    sorted_x=sorted(x)
    mid=n//2
    if n%2==0:
        median=(sorted_x[mid-1]+sorted_x[mid])/2
    else:
        median=sorted_x[mid]
    counts=Counter(x)
    max_freq=max(counts.values())
    modes=[val for val,count in counts.items() if count==max_freq]
    mode=modes[0]
    return {"mean":mean,"median":median,"mode":mode}
    pass