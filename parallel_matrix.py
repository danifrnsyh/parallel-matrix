import time
import random
from multiprocessing import Process, Queue, cpu_count

# Ukuran matrix
N = 300

# Generate matrix random
A = [[random.randint(1, 10) for _ in range(N)] for _ in range(N)]
B = [[random.randint(1, 10) for _ in range(N)] for _ in range(N)]

def multiply_part(start_row, end_row, q):
    partial_result = []

    for i in range(start_row, end_row):
        row = []
        for j in range(N):
            total = 0
            for k in range(N):
                total += A[i][k] * B[k][j]
            row.append(total)
        partial_result.append((i, row))

    q.put(partial_result)

if __name__ == "__main__":
    processes = []
    q = Queue()
    num_processes = cpu_count()
    rows_per_process = N // num_processes

    start = time.time()

    for i in range(num_processes):
        start_row = i * rows_per_process
        end_row = (i + 1) * rows_per_process if i != num_processes - 1 else N
        p = Process(target=multiply_part, args=(start_row, end_row, q))
        processes.append(p)
        p.start()

    result = [None] * N

    for _ in processes:
        partial = q.get()
        for row_index, row_value in partial:
            result[row_index] = row_value

    for p in processes:
        p.join()

    end = time.time()

    print("Parallel Matrix Multiplication Done")
    print("Jumlah core digunakan:", num_processes)
    print("Ukuran Matrix:", N, "x", N)
    print("Waktu eksekusi (detik):", end - start)