import numpy as np
import matplotlib.pyplot as plt

from FunctionsForNM import FFNM

Ir = 100
It = 100

ct = 1.47
kt = 0.37
R = 5
T = 5


def TDMA(f, a, b, c):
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


def calculate():
    ht = T / It
    hr = R / Ir
    gam = (ht / (hr * hr))
    a = [-kt * gam * (1 + (1 / i)) for i in range(2, Ir)]
    a.insert(0, -6 * kt * gam)

    c = [-kt * gam * (1 - (1 / i)) for i in range(1, Ir)]
    b = [(ct + 2 * gam * kt) for i in range(0, Ir)]
    b[0] = ct + 6 * kt * gam

    X_R = np.linspace(0, R, Ir, endpoint=True)  # Задание пространства X
    X_T = np.linspace(0, T, It, endpoint=True)
    Y = np.empty((It, Ir))  # Задание пространства Y
    labelT = ['' for _ in range(It)]  # Задание массива названий функций
    labelR = ['' for _ in range(Ir)]

    u = [4 * round(i / Ir) for i in range(Ir, 0, -1)]
    Y[0] = u
    labelT[0] = "t = 0"
    for j in range(1, It):
        f = np.zeros(Ir)
        for i in range(Ir):
            f[i] = ct * u[i]
            labelR[i] = "r = " + str(round(i * hr, 2))
        u = TDMA(f, a, b, c)
        Y[j] = u
        labelT[j] = "t = " + str(round(j * ht, 2))
    FFNM.plot_func_differential1_R(X_R, Y, labelT, 25)
    FFNM.plot_func_differential1_T(X_T, Y.T, labelR, 25)
