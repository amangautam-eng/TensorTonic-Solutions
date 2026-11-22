import numpy as np
import math

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    len_x=len(x)

    mean=sum(x)

    sq_sum=0
    for val in x:
        sq_sum+= (val*val)

    var=float((sq_sum-(mean**2)/len_x)/(len_x-1))

    std_dev=float(math.sqrt(var))

    return {
        "variance":var,
        "standard_deviation":std_dev
    }