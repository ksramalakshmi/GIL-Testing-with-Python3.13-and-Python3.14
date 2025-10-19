import threading
import math
import time
import sys

def factorial_task():
    for _ in range(20):
        math.factorial(50000)

threads = []
start = time.time()

for i in range(6):
    t = threading.Thread(target=factorial_task)
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print(f"Total time: {time.time() - start:.2f}s")