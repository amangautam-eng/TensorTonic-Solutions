from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    len_x=len(x)
    if len_x==0:
        return {
        "mean":0,
        "median":0,
        "mode":0
    } 
    mean=sum(x)/len_x
    x=sorted(x)
    #Median
    if len_x%2==0:
        median=float((x[len_x//2]+x[len_x//2-1])/2)
    else:
        median=float(x[(len_x-1)//2])

    #Mode
    cnt=Counter(x)
    mode=float(cnt.most_common(1)[0][0])

    return {
        "mean":mean,
        "median":median,
        "mode":mode
    }
        