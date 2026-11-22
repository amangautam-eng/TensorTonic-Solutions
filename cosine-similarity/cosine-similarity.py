import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    a=np.array(a)
    b=np.array(b)

    dot=np.dot(a,b)
    mod_a=np.linalg.norm(a)
    mod_b=np.linalg.norm(b)

    den=mod_a*mod_b
    if den==0:
        return 0.0
    return float(dot/den)