import multiprocessing
import math
import sys
import time

## Increase the maximum number of digits for integer string conversion
sys.set_int_max_str_digits(100000)

## Function to calculate factorial of a number
def factorial(n):
    result = math.factorial(n)
    return result

if __name__ == "__main__":
    numbers = [5000, 6000, 7000, 8000]
    start_time = time.time()

    ## Create a multiprocessing pool and calculate factorials in parallel
    with multiprocessing.Pool() as pool:
        results = pool.map(factorial, numbers)

    end_time = time.time()
    print(f"Results: {results}")
    print(f"Time taken: {end_time - start_time} seconds")