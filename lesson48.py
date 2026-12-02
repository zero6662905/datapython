import time
import random

#Завдання 1

def bubble_sort_stable_check(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j][0] > arr[j + 1][0]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


test_data = [(3, 'a'), (1, 'b'), (3, 'c'), (2, 'd')]

bubble_sort_stable_check(test_data)
print(test_data)

#Завдання 2

def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


data = random.sample(range(100000), 10000)

arr_copy = data[:]
start = time.time()
bubble_sort(data)
end = time.time()
print(f"Bubble Sort time: {end - start:.4f} c")

start = time.time()
arr_copy.sort()
end = time.time()
print(f"Built-in sort time: {end - start:.4f} c")
