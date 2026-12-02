# завдання 1
from collections import deque

graph = {
    "Андрій": ["Олег", "Марія"],
    "Олег": ["Андрій", "Іван", "Софія"],
    "Марія": ["Андрій", "Петро"],
    "Іван": ["Олег", "Дмитро"],
    "Софія": ["Олег", "Анна"],
    "Петро": ["Марія", "Дмитро"],
    "Дмитро": ["Іван", "Петро"],
    "Анна": ["Софія"]
}


def bfs_social_network(graph, start, max_steps=2):
    visited = {start}
    queue = deque([(start, 0)])
    result = []

    while queue:
        person, distance = queue.popleft()

        if distance == max_steps:
            continue

        for friend in graph[person]:
            if friend not in visited:
                visited.add(friend)
                result.append(friend)
                queue.append((friend, distance + 1))

    return result


start_person = "Андрій"

people = bfs_social_network(graph, start_person)

print("Початкова особа:", start_person)
print("Люди на відстані не більше 2 кроків:")
print(people)