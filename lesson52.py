import time
import random
import tracemalloc
import sys

sys.setrecursionlimit(3000)

def linear_search_iterative(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i

    return -1

def linear_search_recursive(arr, target, index=0):
    if index >= len(arr):
        return -1

    if arr[index] == target:
        return index

    return linear_search_recursive(arr, target, index + 1)


data = random.sample(range(10000), 1000)
target = data[-1]

start = time.perf_counter()
result1 = linear_search_iterative(data, target)
end = time.perf_counter()

iterative_time = end - start

tracemalloc.start()
linear_search_iterative(data, target)
iterative_memory = tracemalloc.get_traced_memory()[1]
tracemalloc.stop()

start = time.perf_counter()
result2 = linear_search_recursive(data, target)
end = time.perf_counter()

recursive_time = end - start

tracemalloc.start()
linear_search_recursive(data, target)
recursive_memory = tracemalloc.get_traced_memory()[1]
tracemalloc.stop()

print("Ітеративний пошук:")
print("Знайдений індекс:", result1)
print(f"Час виконання: {iterative_time:.8f} секунд")
print("Використання пам'яті:", iterative_memory, "байт")

print("\nРекурсивний пошук:")
print("Знайдений індекс:", result2)
print(f"Час виконання: {recursive_time:.8f} секунд")
print("Використання пам'яті:", recursive_memory, "байт")
