"""
	CS660 - Week 7 Assignment 1
	Student Name: Khushbu Joshi
"""
import random
import time
import tracemalloc
import heapq

# Quick Sort
def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)

# Merge Sort
def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

# Heap Sort
def heap_sort(arr):

    heap = arr.copy()
    heapq.heapify(heap)
    sorted_list = []
    while heap:
        sorted_list.append(heapq.heappop(heap))

    return sorted_list

# Reusable Benchmark Function
def benchmark(sort_function, input_list, iterations=5):
    total_time = 0
    peak_memory = 0
    for _ in range(iterations):
        data = input_list.copy()
        tracemalloc.start()
        start_time = time.perf_counter()
        sort_function(data)
        end_time = time.perf_counter()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        total_time += (end_time - start_time)
        if peak > peak_memory:
            peak_memory = peak
    average_time_ms = (total_time / iterations) * 1000
    peak_memory_mb = peak_memory / (1024 * 1024)

    return average_time_ms, peak_memory_mb

# Save Results to File
def save_results(results, filename="benchmark_results.txt"):
    with open(filename, "w") as file:
        file.write("Sorting Benchmark Results\n")
        file.write("=" * 40 + "\n\n")

        for algorithm, values in results.items():
            file.write(f"{algorithm}\n")
            file.write(f"Average Time: {values['time']:.2f} ms\n")
            file.write(f"Peak Memory: {values['memory']:.2f} MB\n")

            if values["time"] < 400:
                file.write("Time Requirement: Met\n")
            else:
                file.write("Time Requirement: Not Met\n")

            if values["memory"] < 50:
                file.write("Memory Requirement: Met\n")
            else:
                file.write("Memory Requirement: Not Met\n")

            file.write("\n")


# Main Program
if __name__ == "__main__":

    SIZE = 100000
    ITERATIONS = 5

    print("Generating random data...")
    data = [random.randint(1, 1000000) for _ in range(SIZE)]

    algorithms = {
        "Quick Sort": quick_sort,
        "Merge Sort": merge_sort,
        "Heap Sort": heap_sort
    }

    results = {}
    print("\nBenchmark Results")
    print("=" * 40)

    for name, function in algorithms.items():
        avg_time, peak_memory = benchmark(function,data,ITERATIONS)

        results[name] = {"time": avg_time,"memory": peak_memory}
        print(f"\n{name}")
        print(f"Average Time: {avg_time:.2f} ms")
        print(f"Peak Memory : {peak_memory:.2f} MB")

        if avg_time < 400:
            print("Time Requirement: Met")
        else:
            print("Time Requirement: Not Met")

        if peak_memory < 50:
            print("Memory Requirement: Met")
        else:
            print("Memory Requirement: Not Met")

    save_results(results)
    print("\nResults have been saved to benchmark_results.txt")