#Завдання 1

def selection_sort_descending_search(arr):
    n = len(arr)

    for i in range(n - 1, 0, -1):
        max_index = 0

        for j in range(1, i + 1):
            if arr[j] > arr[max_index]:
                max_index = j

        arr[i], arr[max_index] = arr[max_index], arr[i]

    return arr


numbers = [64, 25, 12, 22, 11, 90, 5]
selection_sort_descending_search(numbers)
print("Відсортований список:", numbers)
