## Processes that run in parallel
## CPU-Bound Tasks - When your program spends a lot of time performing computations, such as mathematical calculations, data processing, or image processing, multiprocessing can help improve performance by utilizing multiple CPU cores to perform computations in parallel.
## Parallel execution - Multiple cores of the CPU
import multiprocessing
import time

def square_numbers():
    for i in range(5):
        time.sleep(1)
        print(f"Square: {i * i}")

def cube_numbers():
    for i in range(5):
        time.sleep(1.5)
        print(f"Cube: {i * i * i}")

if __name__ == "__main__":
    ## Create 2 processes
    p1 = multiprocessing.Process(target=square_numbers)
    p2 = multiprocessing.Process(target=cube_numbers)
    t = time.time()

    ## Start the processes
    p1.start()
    p2.start()

    ## Wait for both processes to finish
    p1.join()
    p2.join()

    finished_time = time.time() - t
    print(f"Finished in {finished_time} seconds")