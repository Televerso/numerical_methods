import numpy as np
import matplotlib.pyplot as plt

def make_IK_comp(tau, I_vals: list, K_vals: list, rad):
    def TDMA():
        alpha = np.empty(shape=Ir, dtype=float)
        beta = np.empty(shape=Ir, dtype=float)
        x = np.empty(shape=Ir, dtype=float)
        y = b[0]
        alpha[0] = -a[0] / y
        beta[0] = f[0] / y
        for i in range(1, Ir - 1):
            y = b[i] + c[i] * alpha[i - 1]
            alpha[i] = -a[i] / y
            beta[i] = (f[i] - c[i] * beta[i - 1]) / y
        y = b[Ir - 1] + c[Ir - 2] * alpha[Ir - 2]
        beta[Ir - 1] = (f[Ir - 1] - c[Ir - 2] * beta[Ir - 2]) / y

        x[Ir - 1] = beta[Ir - 1]
        for i in range(Ir - 2, -1, -1):
            x[i] = alpha[i] * x[i + 1] + beta[i]
        return x

    if len(I_vals) != len(K_vals): return -1

    mega_Y = []
    val_in_r = []

    for graph in range(len(I_vals)):
        Ir = I_vals[graph]
        It = K_vals[graph]

        ct = 1.47
        kt = 0.37
        R = 5
        T = 5

        ht = T / It
        hr = R / Ir
        gam = (ht / (hr * hr))
        a = [-kt * gam * (1 + (1 / i)) for i in range(2, Ir)]
        a.insert(0, -6 * kt * gam)

        c = [-kt * gam * (1 - (1 / i)) for i in range(1, Ir)]
        b = [(ct + 2 * gam * kt) for i in range(0, Ir)]
        b[0] = ct + 6 * kt * gam

        X_R = np.linspace(0, R, Ir, endpoint=True)  # Задание пространства X
        Y = np.empty((It, Ir))  # Задание пространства Y
        labelT = ['' for _ in range(It)]  # Задание массива названий функций

        u = [4 * round(i / Ir) for i in range(Ir, 0, -1)]
        Y[0] = u
        labelT[0] = "Разностное решение для " + "t = 0" + ', I = ' + str(Ir) + ', K = ' + str(
                It)
        for j in range(1, It):
            f = np.zeros(Ir)
            for i in range(Ir):
                f[i] = ct * u[i]
            u = TDMA()
            Y[j] = u
            labelT[j] = "Разностное решение для " + "t = " + str(round(j * ht, 2)) + ', I = ' + str(Ir) + ', K = ' + str(
                It)

        d_time = round(tau / ht)
        if d_time >= It: d_time = It - 1
        d_rad = round(rad / hr)
        if d_rad >= Ir: d_rad = Ir - 1
        mega_Y.append([X_R, Y[d_time], labelT[d_time]])
        val_in_r.append([Y[d_time][d_rad],str(labelT[d_time]+" r = "+str(rad))])

    R = 5  # радиус шара
    k = 0.37  # коэффициент теплопроводности
    c = 1.47  # объемная теплоемкость
    Ir = 101  # Количество шагов по r
    T = tau

    # Точности измерений
    pres = 200

    X = np.linspace(0, R, Ir, endpoint=True)  # Задание пространства X
    Y = np.empty((Ir))  # Задание пространства Y
    labelT = ''  # Задание массива названий функций

    # Расчитываем функции для каждой точности измерений отдельно

    # Расчитываем значения для r = 0
    r = 0
    # Считаем сумму ряда для фиксированного N
    S = 0
    for n in range(1, pres):
        # Расчет интегрального коэффициента
        intA = (2 * np.sin(np.pi * n / 2)) / ((np.pi * n) ** 2) - (np.cos(np.pi * n / 2)) / (np.pi * n)
        # Расчет экспоненты
        expB = np.e ** -(((np.pi * n / R) ** 2) * (k * T / c))
        # Произведение и подсчет суммы ряда
        S = S + intA * expB * n
    # Домножение на коэффициент и занесение расчитанного значения функции в точке r
    Y[0] = (4 * np.pi) * S
    # переход к следущему значению r
    r = r + R / (Ir - 1)

    # Считаем суммы рядов для остальных значений r
    for j in range(1, Ir):
        # Считаем сумму ряда для фиксированного N
        S = 0
        for n in range(1, pres):
            # Расчет интегрального коэффициента
            intA = (2 * np.sin(np.pi * n / 2)) / ((np.pi * n) ** 2) - (np.cos(np.pi * n / 2)) / (np.pi * n)
            # Расчет экспоненты
            expB = np.e ** -(((np.pi * n / R) ** 2) * (k * T / c))
            # Расчет синуса
            sinC = np.sin(np.pi * n * r / R)
            # Произведение и подсчет суммы ряда
            S = S + intA * expB * sinC
        # Домножение на коэффициент и занесение расчитанного значения функции в точке r
        Y[j] = (4 * R / r) * S
        # переход к следущему значению r
        r = r + R / (Ir - 1)
    # Задание имени графику с учетом его временного промежутка и заданного количества слагаемых ряда
    labelT = "Аналитическое решение для " + 't = ' + str(round(tau, 2))

    mega_Y.append([X, Y, labelT])
    d_rad = round(rad / (R / (Ir - 1)))
    val_in_r.append([Y[d_rad],str(labelT+str(" r = " + str(round(rad, 2))))])

    def plot_funcs(dim):
        # Создание объектов артборда и холста
        plt.figure(figsize=(12, 8), dpi=80)
        ax = plt.subplot()

        # Удаляем верхнюю и правую прямоугольные границы
        ax.spines['right'].set_color('none')
        ax.spines['top'].set_color('none')

        # Установить направление данных на координатной оси
        # 0 согласуется с нашей общей декартовой системой координат, 1 - противоположность
        ax.xaxis.set_ticks_position('bottom')
        ax.spines['bottom'].set_position(('data', 0))
        ax.yaxis.set_ticks_position('left')
        ax.spines['left'].set_position(('data', 0))

        # Подготовить данные, использовать распаковку последовательности
        # X = np.linspace(-5, 5, 101, endpoint=True)  # указываем значения, которые будет принимать X
        # Y = np.cos(X) + 1  # вычисляем функции y=f(x)=ln(x+5)

        # Строим графики функций по точности и времени
        # Цвет графика определяем так:
        # R - обратная разность градации по точности и градации то времени
        # G - прямая градация по номеру графика относительно времени
        # B - прямая градация по номеру графика относительно точности
        # Название графика присваивается тут

        for graph in range(len(dim)):
            GG = ((graph + 0.5) * (1 / len(dim)))
            BB = 0.5
            RR = abs(1 - BB - (graph * (1 / len(dim))))
            plt.plot(dim[graph][0], dim[graph][1], color=(RR, GG, BB), linewidth=1.5, linestyle="-",
                     label=dim[graph][2])

        # Усталавливаем границы оси OX
        plt.xlim(X.min(), X.max())
        # подписываем ось OX
        plt.xticks([0, 1, 2, 3, 4, 5],
                   [r'$0$', r'$1$', r'$2$', r'$3$', r'$4$', r'$5$'])

        # Усталавливаем границы оси OY
        plt.ylim(Y.min(), Y.max())
        # подписываем ось OY
        plt.yticks([1, 2, 3, 4, 5, 6],
                   [r'$1$', r'$2$', r'$3$', r'$4$', r'$5$', r'$6$'])

        plt.box()  # Добавляем насечки на оси

        # Рисуем стрелку по оси OX
        plt.arrow(0, 0, 5.3, 0, width=0.015, color="k",
                  clip_on=False, head_width=0.12, head_length=0.12)
        plt.text(5.2, -0.4, "r", fontsize=12)  # Добавляем подпись к оси

        # Рисуем стрелку по оси OY
        plt.arrow(0, 0, 0, 6.5, width=0.015, color="k",
                  clip_on=False, head_width=0.12, head_length=0.12)
        plt.text(-0.4, 6.4, "u(r,t)", fontsize=14)  # Добавляем подпись к оси

        plt.legend(loc='best', frameon=False, fontsize=14)  # положение легенды, сама легенда
        plt.grid()  # добавление сетки
        plt.show()  # вывод графика

    plot_funcs(mega_Y)
    return val_in_r