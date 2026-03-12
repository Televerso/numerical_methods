import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


# Рисует срезы сфер по набору функций Y, сохраняя изображения в файлы jpg
def draw(Y1):
    # Функция для окрашивания пикселей в зависимости от температуры (можно менять)
    def make_color(temp):
        temp = abs(temp)
        blue = np.cos(temp * np.pi / 2)
        green = 0
        red = 0
        if blue < 0.001:
            blue = 0
        if temp <= 1:
            green = np.sin(temp * np.pi / 2)
        elif temp <= 2:
            green = 1
            red = np.sin(temp * np.pi / 2 - np.pi) + 1
        elif temp <= 4:
            green = abs(np.cos(temp * np.pi / 2))
            red = 1
        else:
            red, green, blue = 1, 1, 1
        return 255 * red, 255 * green, 255 * blue

    W = 256  # Ширина изображения
    H = 256  # Высота изображения
    centrX = int(W / 2)  # Середина изображения по длинне
    centrY = int(H / 2)  # Середина изображения по высоте

    # Отрисовываем отдельный кадр
    for t in range(len(Y1)):
        # Создаем изображение
        img = np.full((W, H, 3), 255, dtype=np.uint8)
        # Попиксельно рисуем срез сферы
        for i in range(W):
            for j in range(H):
                # Расчитываем относительные координаты сферы в пределе от 0 до 1
                a = (i-centrX)/centrX
                b = (j-centrY)/centrY
                # Игнорируем пиксели вне сферы
                if a*a+b*b < 1:
                    # Рисуем пиксель
                    img[i,j] = make_color(Y1[t, int(np.sqrt(a*a+b*b)*(len(Y1[0])))])
        # Сохраняем изображение
        image = Image.fromarray(img, 'RGB')
        image.save("Vis/image" + str(t) + ".jpg")


# Строим графики набора функций Y с набором названий lbl
# Каждой функции соответствует свое название
def plot_func_analyt1(X, Y2, lbl):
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
    for y in range(Y2.shape[1]):
        for hp in range(Y2.shape[0]):
            GG = ((y+0.5) * (1 / Y2.shape[1]))
            BB = (hp * (1 / Y2.shape[0]))
            RR = abs(1-BB - (y * (1 / Y2.shape[1])))
            plt.plot(X, Y2[hp, y], color=(RR, GG, BB), linewidth=1.5, linestyle="-", label=lbl[hp][y])

    # Усталавливаем границы оси OX
    plt.xlim(X.min(), X.max())
    # подписываем ось OX
    plt.xticks([0, 1, 2, 3, 4, 5],
               [r'$0$', r'$1$', r'$2$', r'$3$', r'$4$', r'$5$'])

    # Усталавливаем границы оси OY
    plt.ylim(Y2.min(), Y2.max())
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

# Строим графики набора функций Y с набором названий lbl
# Каждой функции соответствует свое название
def plot_func_analyt2_R(X, Y2, lbl):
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
    for y in range(Y2.shape[0]):
        GG = ((y + 0.5) * (1 / Y2.shape[0]))
        BB = 0
        RR = abs(1 - BB - (y * (1 / Y2.shape[0])))
        plt.plot(X, Y2[y], color=(RR, GG, BB), linewidth=1.5, linestyle="-", label=lbl[y])

    # Усталавливаем границы оси OX
    plt.xlim(X.min(), X.max())
    # подписываем ось OX
    plt.xticks([0, 1, 2, 3, 4, 5],
               [r'$0$', r'$1$', r'$2$', r'$3$', r'$4$', r'$5$'])

    # Усталавливаем границы оси OY
    plt.ylim(Y2.min(), Y2.max())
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


def plot_func_analyt2_T(X, Y2, lbl, n_div):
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
    if n_div == 1:
        Y2 = Y2[0]
        lbl = lbl[0]
    else:
        Y2 = Y2[0:-1:int((Y2.shape[0]-1)/(n_div-1))-1]
        lbl = lbl[0:-1:int((len(lbl)-1)/(n_div-1))-1]

    for y in range(Y2.shape[0]):
        GG = ((y + 0.5) * (1 / Y2.shape[0]))
        BB = 0
        RR = abs(1 - BB - (y * (1 / Y2.shape[0])))
        plt.plot(X, Y2[y], color=(RR, GG, BB), linewidth=1.5, linestyle="-", label=lbl[y])

    # Усталавливаем границы оси OX
    plt.xlim(X.min(), X.max())
    # подписываем ось OX

    # Усталавливаем границы оси OY
    plt.ylim(Y2.min(), Y2.max())
    # подписываем ось OY

    plt.box()  # Добавляем насечки на оси

    # Рисуем стрелку по оси OX
    plt.arrow(0, 0, X[-1], 0, width=0.015, color="k",
              clip_on=False, head_width=0.12, head_length=0.12)
    plt.text(5.2, -0.4, "r", fontsize=12)  # Добавляем подпись к оси

    # Рисуем стрелку по оси OY
    plt.arrow(0, 0, 0, 6.5, width=0.015, color="k",
              clip_on=False, head_width=0.12, head_length=0.12)
    plt.text(-0.4, 6.4, "u(r,t)", fontsize=14)  # Добавляем подпись к оси

    plt.legend(loc='best', frameon=False, fontsize=14)  # положение легенды, сама легенда
    plt.grid()  # добавление сетки
    plt.show()  # вывод графика

# Строим графики набора функций Y с набором названий lbl
# Каждой функции соответствует свое название
def plot_func_differential1_R(X, Y, lbl, n_div):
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
    for y in range(Y.shape[0]):
        if (y%n_div == 0) or (y==Y.shape[0]-1):
            GG = ((y + 0.5) * (1 / Y.shape[0]))
            BB = 0
            RR = abs(1 - BB - (y * (1 / Y.shape[0])))
            plt.plot(X, Y[y], color=(RR, GG, BB), linewidth=1.5, linestyle="-", label=lbl[y])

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

def plot_func_differential1_T(X, Y2, lbl, n_div):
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

    for y in range(Y2.shape[0]):
        if (y % n_div == 0) or (y == Y2.shape[0] - 1):
            GG = ((y + 0.5) * (1 / Y2.shape[0]))
            BB = 0
            RR = abs(1 - BB - (y * (1 / Y2.shape[0])))
            plt.plot(X, Y2[y], color=(RR, GG, BB), linewidth=1.5, linestyle="-", label=lbl[y])

    # Усталавливаем границы оси OX
    plt.xlim(X.min(), X.max())
    # подписываем ось OX

    # Усталавливаем границы оси OY
    plt.ylim(Y2.min(), Y2.max())
    # подписываем ось OY

    plt.box()  # Добавляем насечки на оси

    # Рисуем стрелку по оси OX
    plt.arrow(0, 0, X[-1], 0, width=0.015, color="k",
              clip_on=False, head_width=0.12, head_length=0.12)
    plt.text(5.2, -0.4, "t", fontsize=12)  # Добавляем подпись к оси

    # Рисуем стрелку по оси OY
    plt.arrow(0, 0, 0, 4.4, width=0.015, color="k",
              clip_on=False, head_width=0.12, head_length=0.12)
    plt.text(-0.4, 4.4, "u(r,t)", fontsize=14)  # Добавляем подпись к оси

    plt.legend(loc='best', frameon=False, fontsize=14)  # положение легенды, сама легенда
    plt.grid()  # добавление сетки
    plt.show()  # вывод графика