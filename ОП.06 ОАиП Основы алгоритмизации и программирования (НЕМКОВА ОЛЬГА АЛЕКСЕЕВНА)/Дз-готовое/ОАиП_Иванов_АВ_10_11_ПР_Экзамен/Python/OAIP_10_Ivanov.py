# Иванов Антон Владимирович, РУП11-26Поз

deposits = []

while True:
    amount = int(input("Введите сумму (0 — завершить ввод): "))
    if amount == 0:
        break
    if amount < 0:
        continue
    deposits.append(amount)

if deposits:
    print("Суммы в копилке:", *deposits)
else:
    print("Копилка пуста, вы не положили ни рубля")
print("Количество взносов:", len(deposits))
print("Общая сумма:", sum(deposits))
