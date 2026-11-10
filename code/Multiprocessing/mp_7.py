import multiprocessing as mp
import math
import time

def is_prime(number):
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False

    limit = int(math.sqrt(number))
    for divisor in range(3, limit + 1, 2):
        if number % divisor == 0:
            return False

    return True

def count_primes_in_range(start, end):
    count = 0
    for number in range(start, end):
        if is_prime(number):
            count += 1
    return count

if __name__ == "__main__":
    start_time = time.perf_counter()

    start = 2
    end = 200000
    cpu_count = mp.cpu_count()

    # Split the range into equal chunks
    chunk_size = (end - start) // cpu_count
    ranges = []

    for i in range(cpu_count):
        s = start + i * chunk_size
        e = start + (i + 1) * chunk_size if i < cpu_count - 1 else end
        ranges.append((s, e))

    with mp.Pool(processes=cpu_count) as pool:
        results = pool.starmap(count_primes_in_range, ranges)

    total = sum(results)
    elapsed = time.perf_counter() - start_time

    print("Prime count:", total)
    print(f"Parallel time: {elapsed:.2f} seconds")