import threading
import time
from concurrent.futures import ThreadPoolExecutor

def square(num):
    print(f"square: {num*num}")
    time.sleep(1)

def cube(num):
    print(f"cube: {num*num*num}")
    time.sleep(1)

t1 = threading.Thread(target= square, args= (4,))
t2 = threading.Thread(target= cube, args= (4,))

t1.start()

square(4)

def worker(task):
    print(f"Task {task} running!")

with ThreadPoolExecutor(max_workers=3) as executor:
    executor.submit(worker,1)
    executor.submit(worker,2)
    executor.submit(worker,3)