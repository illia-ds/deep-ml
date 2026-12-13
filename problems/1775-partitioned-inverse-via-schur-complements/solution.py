import numpy as np

def get_M_blocks(M, k) -> tuple[np.array, np.array, np.array, np.array]:
    E = M[:k, :k]
    F = M[:k, k:]
    G = M[k:, :k]
    H = M[k:, k:]
    return E, F, G, H

def get_S(E, F, G, H) -> np.array:
    H_inv = np.linalg.inv(H)
    return E - F @ H_inv @ G

def partitioned_inverse(M, k):
    E, F, G, H = get_M_blocks(M, k)
    S = get_S(E, F, G, H)

    H_inv = np.linalg.inv(H)
    S_inv = np.linalg.inv(S)

    E_new = S_inv
    F_new = -S_inv @ F @ H_inv
    G_new = -H_inv @ G @ S_inv
    H_new = H_inv + H_inv @ G @ S_inv @ F @ H_inv

    return np.block([
        [E_new, F_new],
        [G_new, H_new]
    ])

def block_slogdet(M, k):
    E, F, G, H = get_M_blocks(M, k)
    S = get_S(E, F, G, H)

    sign_H, log_H = np.linalg.slogdet(H)
    sign_S, log_S = np.linalg.slogdet(S)

    return sign_H * sign_S, log_H + log_S


def bordered_inverse(A_inv, b, c):
    b = np.asarray(b).reshape(-1, 1)

    u = A_inv @ b
    s = c - (b.T @ u).item()

    if abs(s) < 1e-12:
        raise ValueError()

    E = A_inv + (u @ u.T) / s
    F = -u / s
    G = -u.T / s
    H = np.array([[1 / s]])

    return np.block([
        [E, F],
        [G, H]
    ])




