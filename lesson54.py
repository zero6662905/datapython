import re

# завдання 1

text = """
Привіт! Мої контакти:
user@gmail.com
student@example.com
"""

pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'

emails = re.findall(pattern, text)

print("Знайдені email-адреси:")
print(emails)

# завдання 2

def find_last_occurrence(text, sub):
    return text.rfind(sub)


def index_last_occurrence(text, sub):
    try:
        return text.rindex(sub)
    except ValueError:
        return -1


text = "Python is great. Python is easy. Python is popular."

print("Пошук за допомогою rfind():")
print(find_last_occurrence(text, "Python"))
print(find_last_occurrence(text, "Java"))

print("\nПошук за допомогою rindex():")
print(index_last_occurrence(text, "Python"))
print(index_last_occurrence(text, "Java"))