import threading
import time
import random

def train_epoch(batch_id):
    result = 0
    for i in range(10_000_000):
        result += i ** 2
    print(f"Batch {batch_id} training done.")

start = time.time()
threads = []

for i in range(4):
    t = threading.Thread(target=train_epoch, args=(i,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print(f"Epoch training simulation time: {time.time() - start:.2f}s")
