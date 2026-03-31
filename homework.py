import time
import random
import sys

sys.setrecursionlimit(1000000)

class TimeoutException(Exception):
    pass

def bubble_sort(data_list, start_time, limit=120):
    n = len(data_list)
    for i in range(n):
        if time.perf_counter() - start_time > limit:
            raise TimeoutException()
            
        swapped = False
        for j in range(0, n - i - 1):
            if data_list[j] > data_list[j + 1]:
                data_list[j], data_list[j + 1] = data_list[j + 1], data_list[j]
                swapped = True
        if not swapped:
            break
    return data_list

def insertion_sort(data_list, start_time, limit=120):
    for i in range(1, len(data_list)):
        if i % 100 == 0:
            if time.perf_counter() - start_time > limit:
                raise TimeoutException()
                
        current_value = data_list[i]
        left_position = i - 1
        while left_position >= 0 and current_value < data_list[left_position]:
            data_list[left_position + 1] = data_list[left_position]
            left_position -= 1
        data_list[left_position + 1] = current_value
    return data_list

def selection_sort(data_list, start_time, limit=120):
    n = len(data_list)
    for i in range(n):
        if i % 100 == 0:
            if time.perf_counter() - start_time > limit:
                raise TimeoutException()
                
        min_position = i
        for j in range(i + 1, n):
            if data_list[j] < data_list[min_position]:
                min_position = j
        data_list[i], data_list[min_position] = data_list[min_position], data_list[i]
    return data_list

def merge_sort(data_list, start_time, limit=120):
    if time.perf_counter() - start_time > limit:
        raise TimeoutException()
        
    if len(data_list) <= 1:
        return data_list
    mid = len(data_list) // 2
    left_part = merge_sort(data_list[:mid], start_time, limit)
    right_part = merge_sort(data_list[mid:], start_time, limit)
    return merge(left_part, right_part)

def merge(left, right):
    result = []
    i = j = 0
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

def quick_sort(data_list, start_time, limit=120):
    if time.perf_counter() - start_time > limit:
        raise TimeoutException()
        
    if len(data_list) <= 1:
        return data_list
    pivot = data_list[len(data_list) // 2]
    smaller = [x for x in data_list if x < pivot]
    equal = [x for x in data_list if x == pivot]
    larger = [x for x in data_list if x > pivot]
    return quick_sort(smaller, start_time, limit) + equal + quick_sort(larger, start_time, limit)

def measure_time(sort_function, original_data, repetitions=1, limit=120):
    total_time = 0
    try:
        for _ in range(repetitions):
            data_copy = original_data.copy()
            start_time = time.perf_counter()
            sort_function(data_copy, start_time, limit)
            stop_time = time.perf_counter()
            total_time += (stop_time - start_time)
        return total_time / repetitions
    except TimeoutException:
        return "TIMEOUT (>2m)"

dimensions = [500, 50000, 500000]
TIME_LIMIT = 120

algorithms = {
    "Bubble Sort": bubble_sort,
    "Insertion Sort": insertion_sort,
    "Selection Sort": selection_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort
}

print(f"{'Algorithm':<18} | {'Size':<10} | {'Data Type':<15} | {'Avg Time (s)':<15}")
print("-" * 80)

for n in dimensions:
    test_cases = {
        "Random": [random.randint(0, n) for _ in range(n)],
        "Sorted": list(range(n)),
        "Inversed": list(range(n, 0, -1)),
        "Flat": [random.randint(0, 5) for _ in range(n)]
    }
    
    for case_name, data in test_cases.items():
        for alg_name, function in algorithms.items():
            num_repetitions = 10 if n == 500 else 1
            
            print(f"Running {alg_name} for {n} elements ({case_name})...", end="\r")
            
            result = measure_time(function, data, num_repetitions, TIME_LIMIT)
            
            print(" " * 80, end="\r") 
            if isinstance(result, str):
                print(f"{alg_name:<18} | {n:<10} | {case_name:<15} | {result}")
            else:
                print(f"{alg_name:<18} | {n:<10} | {case_name:<15} | {result:.6f}")