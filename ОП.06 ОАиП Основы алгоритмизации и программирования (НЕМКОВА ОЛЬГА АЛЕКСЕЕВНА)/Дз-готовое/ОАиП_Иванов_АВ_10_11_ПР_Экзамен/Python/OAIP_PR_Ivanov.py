# Иванов Антон Владимирович, РУП11-26Поз

# 1. Методы списков
groceries = []
for item in ("молоко", "хлеб", "яйца", "масло"):
    groceries.append(item)

groceries.insert(1, "йогурт")
groceries.remove("хлеб")
removed = groceries.pop()
print("Удалённый элемент:", removed)

groceries.sort()
print("Алфавитный порядок:", groceries)
groceries.reverse()
print("Обратный порядок:", groceries)

# 2а. Счётчик с global
counter = 10

def increment(step):
    global counter
    counter += step
    print("Внутри функции:", counter)

increment(5)
print("Снаружи:", counter)

# 2б. Счётчик с передачей и возвратом значения
def increment_value(current, step):
    updated = current + step
    print("Внутри функции:", updated)
    return updated

counter = 10
counter = increment_value(counter, 5)
print("Снаружи:", counter)

# 3. Формирование отчёта о товарах
def make_report(products):
    lines = []
    total = 0

    for name, price, quantity in products:
        cost = price * quantity
        total += cost
        lines.append(
            f"Товар: {name}, цена: {price:.2f} руб., "
            f"кол-во: {quantity} шт. — итого: {cost:.2f} руб."
        )

    lines.append(f"Итого общая сумма: {total:.2f} руб.")
    return "\n".join(lines)

products = [("хлеб", 45.50, 2), ("молоко", 89.90, 1)]
print(make_report(products))
