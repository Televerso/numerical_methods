import numpy as np

from FunctionsForNM import FFNM


Ir = 24 # Шаги по r
It = 100 # Шаги по t

ct = 1.47 # Коэффициент c
kt = 0.37 # Коэффициент k
R = 5 # r максимальное / радиус сферы
T = 5 # t максимальное / временной промежуток

def calculate():
    hr = R / Ir  # Шаг по r
    ht = T / It  # Шаг по t
    gam = ht / (hr * hr)

    Uik = np.empty(shape=(It, Ir))
    # phi = 4*(np.cos((np.pi*r)/(2*R))**2)
    # Для k=0
    for i in range(Ir):
        Uik[0, i] = 4 * (np.cos((np.pi * i * hr) / (2 * (R - hr))) ** 2)
    # Для всех остальных k
    for t in range(It - 1):
        Uik[t + 1, 0] = (6 * kt * gam / ct) * Uik[t, 1] + (1 - 6 * kt * gam / ct) * Uik[t, 0]

        for i in range(1, Ir - 1):
            Uik[t + 1, i] = (gam * kt / ct) * (
                        (1 + 1 / (i)) * Uik[t, i + 1] - 2 * Uik[t, i] + (1 - 1 / (i)) * Uik[t, i - 1]) + Uik[t, i]

        Uik[t + 1, Ir - 1] = (1 - 1 * gam * kt / ct) * Uik[t, Ir - 1] + (1 * gam * kt / ct) * Uik[t, Ir - 2]

    X = np.linspace(0, R, Ir, endpoint=True)
    label = [' ' for _ in range(It)]
    FFNM.plot_func_differential1_R(X, Uik, label, 15)