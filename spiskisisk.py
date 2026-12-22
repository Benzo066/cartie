print("Задача 1. Список покупок")
spisok = ["хлеб", "молоко", "яйца"]
spisok.append("сыр")
spisok.insert(0, "вода")
spisok.remove("молоко")
print("Итог:", spisok)
print("Длина:", len(spisok))
print()

print("Задача 2. Средний балл")
ocenki = [5, 4, 3, 5, 5, 4, 2]
summa = 0
for o in ocenki:
    summa += o
srednee = summa / len(ocenki)
print("Сумма:", summa)
print(f"Средний балл: {srednee:.2f}")
print()

print("Задача 3. Максимум вручную")
chisla = [17, -4, 32, 8, 32, 0, 15]
maxim = chisla[0]
ind = 0
for i in range(len(chisla)):
    if chisla[i] > maxim:
        maxim = chisla[i]
        ind = i
print("Максимум:", maxim, "индекс:", ind)
print()

print("Задача 4. Только чётные")
chisla = [3, 8, 15, 22, 7, 10, 0, 41]
chetnye = []
for x in chisla:
    if x % 2 == 0:
        chetnye.append(x)
print("Чётные:", chetnye)
print("Количество:", len(chetnye))
print()

print("Задача 5. Циклический сдвиг")
spisok = [1, 2, 3, 4]
novyj = [spisok[-1]]
for i in range(len(spisok) - 1):
    novyj.append(spisok[i])
spisok = novyj
print("Через новый список:", spisok)

spisok = [1, 2, 3, 4]
posl = spisok[-1]
for i in range(len(spisok) - 1, 0, -1):
    spisok[i] = spisok[i - 1]
spisok[0] = posl
print("На месте:", spisok)
print()

print("Задача 6. Проверка сортировки")
def proverka(spisok):
    otsortirovan = True
    for i in range(len(spisok) - 1):
        if spisok[i] > spisok[i + 1]:
            otsortirovan = False
            break
    if otsortirovan:
        print(spisok, "->", "Отсортирован")
    else:
        print(spisok, "->", "Не отсортирован")

proverka([1, 3, 3, 7, 9])
proverka([2, 5, 4, 8])
proverka([6])
