import pickle

# # Об'єкт для серіалізації
# my_data = {"key": "value", "num": 42}

# # Серіалізація об'єкта в байтовий рядок
# serialized_data = pickle.dumps(my_data)
# # Виведе байтовий рядок
# print(serialized_data)  

# # Десеріалізація об'єкта з байтового рядка
# deserialized_data = pickle.loads(serialized_data)
# # Виведе вихідний об'єкт Python
# print(deserialized_data)

# Об'єкт для серіалізації
# my_data = {"key": "value", "num": 100}

# # Серіалізація об'єкта в файл
# with open("data.pickle", "wb") as file:
#     pickle.dump(my_data, file)

# # Десеріалізація об'єкта з файлу
# with open('data.pickle', 'rb') as file:
#     deserialized_data = pickle.load(file)

# # Виведе вихідний об'єкт Python
# print(deserialized_data)

# class Human:
#     def __init__(self, name):
#         self.name = name

# bob = Human("Bob")
# with open("instance.pickle", "wb") as file:
#     pickle.dump(bob, file)


# with open("instance.pickle", "rb") as file:
#     loaded_instance = pickle.load(file)

# print(loaded_instance.name)

import json

# some_data = {
#     "key": "value",
#     2: [1, 2, 3],
#     "my_tuple": (5, 6),
#     "my_dict": {"key": "value"},
# }

# json_string = json.dumps(some_data)
# print(json_string)
# unpacked_some_data = json.loads(json_string)
# print(unpacked_some_data)

# # Python об'єкт (словник)
# data = {"name": "Gupalo Vasyl", "age": 30, "isStudent": True}

# # Серіалізація у файл
# with open("data.json", "w", encoding="utf-8") as f:
#     json.dump(data, f)

# Десеріалізація з файлу
# with open("data.json", "r", encoding="utf-8") as f:
#     data_from_file = json.load(f)
#     print(data_from_file)

# import json

# Python об'єкт (словник)
# data = {"name": "Гупало Василь", "age": 30, "isStudent": True}

# # Серіалізація у файл
# with open("data.json", "w", encoding="utf-8") as f:
#     json.dump(data, f, ensure_ascii=False, indent=4)

import csv

# Відкриваємо CSV файл
# with open("data.csv", newline="", encoding="utf-8") as csvfile:
#     # Створюємо об'єкт reader
#     reader = csv.reader(csvfile, delimiter=",")
#     # Проходимося по кожному рядку у файлі
#     for row in reader:
#         print(", ".join(row))

# # Дані для запису
# rows = [
#     ["name", "age", "specialty"],
#     ["Василь Гупало", 30, "Математика"],
#     ["Марія Петренко", 22, "Фізика"],
#     ["Олександр Коваленко", 20, "Інформатика"],
# ]

# # Відкриваємо файл для запису
# with open("data.csv", "w", newline="", encoding="utf-8") as csvfile:
#     # Створюємо об'єкт writer
#     writer = csv.writer(csvfile, delimiter=",")
#     # Записуємо рядки даних
#     writer.writerows(rows)

# # Запис у CSV файл зі словників
# with open("students.csv", "w", newline="", encoding="utf-8") as csvfile:
#     fieldnames = ["name", "age", "specialty"]
#     writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

#     writer.writeheader()
#     writer.writerow({"name": "Олег Олегов", "age": 23, "specialty": "Історія"})
#     writer.writerow({"name": "Анна Сергіївна", "age": 22, "specialty": "Біологія"})

# # Читання з CSV файлу в словники
# with open("students.csv", newline="", encoding="utf-8") as csvfile:
#     reader = csv.DictReader(csvfile)
#     for row in reader:
#         print(row["name"], row["age"], row["specialty"])


class Robot:
    def __init__(self, name, battery_life):
        self.name = name
        self.battery_life = battery_life
        # Цей атрибут ми не збираємось серіалізувати
        self.is_active = False  

    def __getstate__(self):
        state = self.__dict__
        # Видаляємо is_active з серіалізованого стану
        del state['is_active']
        return state

    def __setstate__(self, state):
        # Відновлюємо об'єкт при десеріалізації
        self.__dict__.update(state)
        # Задаємо значення is_active за замовчуванням
        self.is_active = False  

# Створення об'єкта Robot
robot = Robot("Robo1", 100)

# Серіалізація об'єкта
serialized_robot = pickle.dumps(robot)

# Десеріалізація об'єкта
deserialized_robot = pickle.loads(serialized_robot)

print(deserialized_robot.__dict__)
