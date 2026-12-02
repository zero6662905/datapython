#Завдання 1
def count_vowels(s):
    vowels = "aeiou"
    count = 0

    for letter in s.lower():
        if letter in vowels:
            count += 1

    return count


print(count_vowels("hello world"))

#Завдання 2
def flatten_list(nested_list):
    result = []

    for sublist in nested_list:
        for item in sublist:
            result.append(item)

    return result


print(flatten_list([[1, 2], [3, 4], [5, 6]]))
