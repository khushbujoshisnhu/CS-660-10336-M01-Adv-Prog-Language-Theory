import threading
import time

# shared memory pool
memory_pool = []
# lock for thread safety
lock = threading.Lock()
# create objects
def worker(thread_id):
    for i in range(2):
        obj = {"name": f"Object-{thread_id}-{i}","marked": True}
        with lock:
            memory_pool.append(obj)
            print(f"Thread {thread_id} created and allocated {obj['name']}")
        time.sleep(1)
        if i == 1:
            with lock:
                obj["marked"] = False
                print(f"Thread {thread_id} marked {obj['name']} for cleanup")

# mark and sweep cleanup
def cleanup():
    global memory_pool
    with lock:
        print("\nStarting mark-and-sweep cleanup")
        memory_pool = [obj for obj in memory_pool if obj["marked"]]
        print("\nUnused objects reclaimed\n")
        print("Remaining objects in memory:\n")
        for obj in memory_pool:
            print(obj["name"])

# threads
t1 = threading.Thread(target=worker, args=(1,))
t2 = threading.Thread(target=worker, args=(2,))
t3 = threading.Thread(target=worker, args=(3,))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

# cleanup
cleanup()

