price = float(input("Введіть ціну товару (грн): "))
discount = float(input("Введіть знижку (%): "))

total = price - (price * discount / 100)

print("Підсумкова вартість:", round(total, 2), "грн")