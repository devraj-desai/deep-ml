import numpy as np


def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    A = np.asarray(A, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64).reshape(-1)
    m = A.shape[0]
    x = np.zeros(m, dtype=np.float64)
    diag = np.diag(A)
    off_diag = A.copy()
    np.fill_diagonal(off_diag, 0.0)

    for _ in range(n):
        x = (b - off_diag @ x) / diag

    return np.round(x, 4).tolist()