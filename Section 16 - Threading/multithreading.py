## Multithreading
## When to use multithreading?
## I/O bound tasks: When your program spends a lot of time waiting for input/output operations, such as reading from a file, making network requests, or querying a database, multithreading can help improve performance by allowing other threads to run while waiting for I/O operations to complete.
## Concurrent tasks: If your program needs to perform multiple tasks concurrently, such as handling multiple user requests in a web server or processing multiple files simultaneously, multithreading can help achieve better responsiveness and throughput.

import threading
import time

def print_numbers():
    for i in range(5):
        time.sleep(2)  # Simulate a time-consuming task
        print(f"Number: {i}")

def print_letters():
    for letter in "abcde":
        time.sleep(2)  # Simulate a time-consuming task
        print(f"Letter: {letter}")

## Create 2 threads
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)

t = time.time()
## Start the threads
t1.start()
t2.start()

## Wait for both threads to finish
t1.join()
t2.join()
finished_time = time.time() - t
print(f"Finished in {finished_time} seconds")