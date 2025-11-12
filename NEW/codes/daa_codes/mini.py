import numpy as np, threading, time

# Normal matrix multiplication
def normal_mult(A, B):
    n, m = A.shape
    C = np.zeros((n, B.shape[1]))
    for i in range(n):
        for j in range(B.shape[1]):
            for k in range(m):
                C[i][j] += A[i][k] * B[k][j]
    return C

# Multithreaded: one thread per row
def row_mult(A, B):
    C = np.zeros((A.shape[0], B.shape[1]))
    def work(i):
        for j in range(B.shape[1]):
            for k in range(B.shape[0]):
                C[i][j] += A[i][k] * B[k][j]
    threads = [threading.Thread(target=work, args=(i,)) for i in range(A.shape[0])]
    [t.start() for t in threads]; [t.join() for t in threads]
    return C

# Multithreaded: one thread per cell
def cell_mult(A, B):
    C = np.zeros((A.shape[0], B.shape[1]))
    def work(i, j): C[i][j] = sum(A[i][k] * B[k][j] for k in range(A.shape[1]))
    threads = [threading.Thread(target=work, args=(i, j)) for i in range(A.shape[0]) for j in range(B.shape[1])]
    [t.start() for t in threads]; [t.join() for t in threads]
    return C

# Example run
A, B = np.random.randint(0,10,(200,200)), np.random.randint(0,10,(200,200))
for name, func in [("Normal", normal_mult), ("Row-threaded", row_mult), ("Cell-threaded", cell_mult)]:
    t = time.time(); func(A,B); print(f"{name}: {round(time.time()-t,4)}s")
