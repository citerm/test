# Иванов Антон Владимирович, РУП11-26Поз

# 1. Индексы и замена элемента
seasons = ["Весна", "Лето", "Осень", "Зима"]
print(seasons[0])
print(seasons[2])
seasons[2] = "Autumn"
print(seasons)

# 2. Отрицательные индексы
colors = ["красный", "оранжевый", "желтый", "зеленый",
          "голубой", "синий", "фиолетовый"]
print(colors[-1])
print(colors[-2])
print(colors[-len(colors)])

# 3. Срезы списка
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
print(numbers[:3])
print(numbers[2:6])
print(numbers[6:])
print(numbers[-3:])

# 4. Срезы с шагом
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
print(numbers[::2])
print(numbers[1::2])
print(numbers[::3])
print(numbers[2:8:2])

# 5. Разворот списка и сборка строки
word = ["п", "р", "и", "в", "е", "т"]
reversed_word = word[::-1]
print(reversed_word)
print("".join(reversed_word))
