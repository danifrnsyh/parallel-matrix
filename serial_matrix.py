import time
import random

# Ukuran matrix
N = 300

# Generate matrix random
A = [[random.randint(1, 10) for _ in range(N)] for _ in range(N)]
B = [[random.randint(1, 10) for _ in range(N)] for _ in range(N)]

# Matrix hasil
result = [[0 for _ in range(N)] for _ in range(N)]

start = time.time()

# Perkalian matrix (Serial)
for i in range(N):
    for j in range(N):
        for k in range(N):
            result[i][j] += A[i][k] * B[k][j]

end = time.time()

print("Serial Matrix Multiplication Done")
print("Ukuran Matrix:", N, "x", N)
print("Waktu eksekusi (detik):", end - start)