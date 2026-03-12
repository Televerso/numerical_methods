import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

from FunctionsForNM import FFNM


R = 5  # радиус шара
k = 0.37  # коэффициент теплопроводности
c = 1.42  # объемная теплоемкость
Ir = 101  # Количество шагов по r
# T = [0, 0.01, 0.1, 0.5, 1, 2, 5] # Промежутки времени измерений
n_div = 5

T = [0.0]*20
g = 0
for f in range(len(T)):
    T[f] = g
    g = g + 5 / 20
T[0] = 0.0000001

# Точности измерений
pres = [200]

# Трансцендентная функция tan(x) = x, записанная в виде tan(x)/x - 1 = 0
def trans_fX(argX):
    return ((np.tan(argX) / argX) - 1)

# Метод дихотонии с МО, используемый для поиска корней функции
# a1 - левая граница значений
# b1 - правая граница значений
# e1 - точность
def dihotomy(a1, b1, e1):
    l1 = a1
    r1 = b1
    x = (l1 + r1) / 2
    d = e1 / 10
    while (r1 - l1) > 2 * e1:
        if trans_fX(x) < 0:
            r1 = x + d
        else:
            l1 = x - d
        x = (l1 + r1) / 2

    return [x, trans_fX(x)]

# Функция, находящая n_roots корней трансцендентной функции
def spectrum_sqrt_lamda(n_roots):
    eps = 0.000000001  # Задается внутренняя точность
    sqrt_lamda_n = [0]  # Задается пустой массив, который будет заполняться значениями
    l_border = np.pi / 2  # Левая граница для n = 1
    r_border = 3 * np.pi / 2  # Правая граница для n = 1
    for i in range(n_roots):
        # Считаем значения для текущего элемента
        sqrt_lamda_n.append((dihotomy(l_border + eps, r_border - eps, eps)[0] / R))
        # Переходим к следующему отрезку, в котором будет искаться следующий элемент
        l_border = l_border + np.pi
        r_border = r_border + np.pi
    # Возвращаем массив значения
    return sqrt_lamda_n

def calculate():
    X_R = np.linspace(0, R, Ir, endpoint=True)  # Задание пространства X
    X_T = np.array(T)
    Y = np.empty((len(T), Ir))  # Задание пространства Y
    labelR = ['' for _ in range(Ir)]
    labelT = ['' for _ in range(len(T))]  # Задание массива названий функций

    # Расчитываем функции для каждой точности измерений отдельно
    for h in range(len(pres)):
        # Считаем нужное количество значений lamda
        sqrt_lamda = spectrum_sqrt_lamda(pres[h])
        # Расчитываем функцию Y при определенном t
        for i in range(len(T)):
            # Расчитываем значения для r = 0
            r = 0
            # Считаем сумму ряда для фиксированного N
            S = 0
            for n in range(1, pres[h]):
                # Расчет интегрального коэффициента
                int_sin = np.sin(sqrt_lamda[n] * R) * (
                        2 / (sqrt_lamda[n] * sqrt_lamda[n]) - 1 / ((sqrt_lamda[n] - (np.pi / R)) ** 2) - 1 / (
                        (sqrt_lamda[n] + (np.pi / R)) ** 2))
                int_cos = R * np.cos(sqrt_lamda[n] * R) * (
                        -2 / (sqrt_lamda[n]) + 1 / (sqrt_lamda[n] - (np.pi / R)) + 1 / (sqrt_lamda[n] + (np.pi / R)))
                # Расчет экспоненты
                expB = np.exp(-((sqrt_lamda[n] * sqrt_lamda[n]) * (k * T[i] / c)))
                # Синус при r->0 становистя равен lamda*r; lamda домножается на коэффициенты для к аждого члена суммы;
                # r выносится за сумму и сокращается с коэффициентом при сумме
                # Произведение и подсчет суммы ряда
                S = S + (int_sin + int_cos) * expB * sqrt_lamda[n]
            # Домножение на коэффициент и занесение расчитанного значения функции в точке r = 0
            Y[i, 0] = (2 / R) * S
            labelR[0] = str("r = 0, N = " + str(pres[h]))
            # переход к следущему значению r
            r = r + R / (Ir)

            # Считаем суммы рядов для остальных значений r
            for j in range(1, Ir):
                # Считаем сумму ряда для фиксированного N
                S = 0
                for n in range(1, pres[h]):
                    # Расчет интегрального коэффициента
                    int_sin = np.sin(sqrt_lamda[n] * R) * (
                                2 / (sqrt_lamda[n] * sqrt_lamda[n]) - 1 / ((sqrt_lamda[n] - (np.pi / R)) ** 2) - 1 / (
                                    (sqrt_lamda[n] + (np.pi / R)) ** 2))
                    int_cos = R * np.cos(sqrt_lamda[n] * R) * (
                                -2 / (sqrt_lamda[n]) + 1 / (sqrt_lamda[n] - (np.pi / R)) + 1 / (
                                    sqrt_lamda[n] + (np.pi / R)))
                    # Расчет экспоненты
                    expB = np.exp(-((sqrt_lamda[n] * sqrt_lamda[n]) * (k * T[i] / c)))
                    # Расчет синуса
                    sinC = np.sin(sqrt_lamda[n] * r)
                    # Произведение и подсчет суммы ряда
                    S = S + (int_sin + int_cos) * expB * sinC
                # Домножение на коэффициент и занесение расчитанного значения функции в точке r
                Y[i, j] = (2 / (R * r)) * S
                labelR[j] = str("r = " + str(r) + ", N = " + str(pres[h]))
                # переход к следущему значению r
                r = r + R / (Ir)

            # Задание имени графику с учетом его временного промежутка и заданного количества слагаемых ряда
            labelT[i] = str("t = " + str(T[i]) + ", N = " + str(pres[h]))

    FFNM.plot_func_analyt2_R(X_R, Y, labelT)  # Отрисовка графиков
    FFNM.plot_func_analyt2_T(X_T, Y.T, labelR, n_div)  # Отрисовка графиков
    # draw(Y[0])  # Отрисовка срезов шара
