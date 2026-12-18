# Кластеризация частиц по кинетической энергии
# Задача № 32785 с kopmege.ru

def get_distance(A_point, B_point):
    """
    Функция вычисления расстояния между двумя частицами
    :param A_point: кортеж с параметрами точки A
    :param B_point: кортеж с параметрами точки B
    :return: расстояние между точками A и B
    """
    x1, y1, E1, m1, par1 = A_point
    x2, y2, E2, m2, par2 = B_point
    return ((x1-x2)**2 + (y1-y2)**2)**0.5 # формула для вычисления расстояния из условия

f = open("27_32785.txt")
klaster_1, klaster_2,  klaster_3,  klaster_4 = [], [], [], [] # заготовки для кластеров

for st in f:
    *s, pr = st.replace(',', '.').split()
    # s - список параметров (координаты, энергия, масса)
    # pr - признак частицы (римская цифра)
    x, y, Vx, Vy, m = map(float, s) # разбиваем s на переменные
    Energy = 0.5 * m * (Vx ** 2 + Vy ** 2) # вычисляем энергию по формуле из условия

    # Далее заполняем кластеры по визуальным границам, которые мы вычислили через диаграмму в электронной таблице:
    if Energy > 22: klaster_1.append((x, y, Energy, m, pr))
    elif Energy > 16: klaster_2.append((x, y, Energy, m, pr))
    elif Energy > 10: klaster_3.append((x, y, Energy, m, pr))
    else: klaster_4.append((x, y, Energy, m, pr))

# Задача 1 (поиск двух точек с минимальным расстоянием):
min_distance = 10**10 # переменная для поиска минимального расстояния
# Далее просто перебираем все точки данного кластера для поиска минимального расстояния между двумя точками
for A in klaster_1:
    for B in klaster_1:
        if A[4] == "II" and B[4] == "VI" and abs(A[3] - B[3]) <= 0.5: # проверяем условие для двух частиц. В данном случае:
                                                                      # Признак у первой частицы - "II", признак у второй - "VI",
                                                                      # а модуль разности масс не превышает 0.5
            distance = get_distance(A, B)
            min_distance = min(distance, min_distance) # обновляем минимальное расстояние

# Дальше можно либо вывести число и просто заменить klaster_1 на klaster_2, klaster_3 и klaster_4, каждый раз
# запуская программу заново и записывая себе получившуюся min_distance
print(min_distance)
# Либо просто копируем этот фрагмент 4 раза, заменяя кластер и переменную, а потом ищем минимум среди 4-х значений
# Запоминаем кластер, в котором мы нашли эти две точки (теоретически может потребоваться для задачи 2)


# Задача 2 (поиск разности кинетических энергий между точками с наименьшим расстоянием между ними):
min_distance = 10**10
E_min = 0
# Дальше абсолютно тот же код, что выше, но изменяем условие, чтобы помимо min_distance у нас каждый раз обновлялся ещё и E_min
for A in klaster_1: # не забываем, что вместо klaster_1 у нас должен быть тот кластер, в котором мы нашли две точки в задаче 1!!!
    for B in klaster_1:
        if A[4] == "II" and B[4] == "VI" and abs(A[3] - B[3]) <= 0.5:
            distance = get_distance(A, B)
            if min_distance < distance:
                min_distance = distance
                E_min = abs(A[2] - B[2]) # обновляем E_min для новой найденной пары точек, расстояние между которыми на данной
                                         # итерации минимально. В конце мы получим разность кинетических энергий двух точек,
                                         # расстояние между которыми по итогу будет самым минимальным

print(E_min)



# Задача с ЕГКР от 12.12
# def getEn(p):
#     x, y, vx, vy, m, pr = p
#     return 0.5 * m * (vx**2 + vy**2)

# def d(a, b):
#     x1, y1 = a[0], a[1]
#     x2, y2 = b[0], b[1]
#     return ((x2-x1)**2 + (y2-y1)**2)**0.5

# f = open("27_33418.txt")
# kl1 = []
# kl2 = []
# kl3 = []
# kl4 = []
# for line in f:
#     dt = list(map(lambda a: a.replace(",", "."), line.split()))
#     x, y, vx, vy, m = map(float, dt[:-1])
#     pr = dt[-1]
#     data = [x, y, vx, vy, m, pr]
#     en = getEn(data)
#     if en < 8:
#         kl1.append(data)
#     elif 10 < en < 16:
#         kl2.append(data)
#     elif 16 < en < 24:
#         kl3.append(data)
#     elif en > 24:
#         kl4.append(data)

# # kl = kl1
# # s = list(filter(lambda k: k[-1] == "II", kl))
# # kamaz = -1
# # for a in kl:
# #     for b in kl:
# #         d_ = d(a, b)
# #         if d_ > kamaz:
# #             kamaz = d_
# # print(kamaz)
# # 63.83326692643874
# # 62.610099307807026
# # 62.19843706057864
# q1 = 68.14463724487817


# # kl = kl1
# # kamin = 10**10
# # en = -1
# # for a in kl:
# #     s = 0
# #     for b in kl:
# #         s += abs(getEn(a) - getEn(b))
# #     if s < kamin:
# #         kamin = s
# #         en = getEn(a)
# # print(en)
# # 5.941037730386652
# # 13.029494970543363
# # 19.94617687443801
# q2 = 27.012484026869327