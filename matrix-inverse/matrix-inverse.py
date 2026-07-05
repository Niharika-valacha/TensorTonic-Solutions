import numpy as np

def matrix_inverse(A):
    """
    Returns: A_inv of shape (n, n) such that A @ A_inv ≈ I
    """
    # Write code here
    a=np.array(A)

    if a.ndim !=2 or a.shape[0]!=a.shape[1]:
        return None
    try:
        return np.linalg.inv(a)
    except np.linalg.LinAlgError:
        return None
    
    pass
