import threading, time

def worker():
	n = 10_000_000
	while n>0:
		n-=1

start = time.time()
threads = [threading.Thread(target=worker) for _ in range(4)]
[t.start() for t in threads]
[t.join() for t in threads]
print("Elapsed:", round(time.time() - start, 2), "seconds")
