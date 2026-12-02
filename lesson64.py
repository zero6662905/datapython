import matplotlib.pyplot as plt
from collections import Counter
# завдання 1

class MyHashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]
        self.collisions = 0

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self.hash_function(key)

        for item in self.table[index]:
            if item[0] == key:
                item[1] = value
                return

        if len(self.table[index]) > 0:
            self.collisions += 1

        self.table[index].append([key, value])

    def search(self, key):
        index = self.hash_function(key)

        for item in self.table[index]:
            if item[0] == key:
                return item[1]

        return None

    def delete(self, key):
        index = self.hash_function(key)

        for item in self.table[index]:
            if item[0] == key:
                self.table[index].remove(item)
                return True

        return False


data = [
    ("apple", 10),
    ("banana", 20),
    ("orange", 30),
    ("grape", 40),
    ("melon", 50)
]

for size in [5, 10, 20, 50]:
    ht = MyHashTable(size)

    for key, value in data:
        ht.insert(key, value)

    print("Розмір таблиці:", size)
    print("Кількість колізій:", ht.collisions)
    print("Пошук apple:", ht.search("apple"))

    print("Видалення banana:", ht.delete("banana"))
    print("Пошук banana:", ht.search("banana"))
    print("-" * 35)

# завдання 2
data = list(range(1, 101))

m = 10

def modular_hash(key, m):
    return key % m


def multiplicative_hash(key, m, A=0.6180339887):
    return int(m * ((key * A) % 1))


modular_results = [modular_hash(x, m) for x in data]

multiplicative_results = [
    multiplicative_hash(x, m) for x in data
]

modular_counts = Counter(modular_results)
multiplicative_counts = Counter(multiplicative_results)

print("Модульне хешування:")
for i in range(m):
    print(f"Індекс {i}: {modular_counts[i]}")

print("\nМультиплікативне хешування:")
for i in range(m):
    print(f"Індекс {i}: {multiplicative_counts[i]}")

plt.figure(figsize=(8, 4))
plt.bar(range(m), [modular_counts[i] for i in range(m)])
plt.title("Модульне хешування")
plt.xlabel("Індекс")
plt.ylabel("Кількість елементів")
plt.xticks(range(m))
plt.show()

plt.figure(figsize=(8, 4))
plt.bar(range(m), [multiplicative_counts[i] for i in range(m)])
plt.title("Мультиплікативне хешування")
plt.xlabel("Індекс")
plt.ylabel("Кількість елементів")
plt.xticks(range(m))
plt.show()

# завдання 3
def multiplicative_hash(key, m, A):
    return int(m * ((key * A) % 1))


def analyze_hash(keys, m, A):
    hashes = [multiplicative_hash(key, m, A) for key in keys]

    counts = Counter(hashes)

    distribution = [counts[i] for i in range(m)]

    average = sum(distribution) / m
    variance = sum((x - average) ** 2 for x in distribution) / m

    return distribution, variance


keys = list(range(1, 101))

sizes = [10, 20, 50]

constants = [0.5, 0.6180339887, 0.75]

for m in sizes:
    for A in constants:
        distribution, variance = analyze_hash(keys, m, A)

        print("Розмір таблиці:", m)
        print("Константа A:", A)
        print("Розподіл:", distribution)
        print("Дисперсія:", round(variance, 2))
        print("-" * 40)

        plt.figure(figsize=(8, 4))
        plt.bar(range(m), distribution)
        plt.title(f"m = {m}, A = {A}")
        plt.xlabel("Індекс")
        plt.ylabel("Кількість елементів")
        plt.show()
