import numpy as np
import matplotlib.pyplot as plt

# Исходная ф-ия f(x) = [x] на [0, 3.5], продолженная периодически с периодом 7
def f_original(x):
    # Приведение x к одному периоду [0, 7)
    x_mod = np.mod(x, 7)
    y = np.zeros_like(x_mod)
    y[(1 <= x_mod) & (x_mod < 2)] = 1
    y[(2 <= x_mod) & (x_mod < 3)] = 2
    y[(3 <= x_mod) & (x_mod < 3.5)] = 3
    return y

# Чёт периодич. продолжение ф-ии для построения косинусного ряда Фурье
def f_even(x):
    # Приведение x к промежутку [-3.5, 3.5] для построения периодического продолжения
    x_red = np.mod(x + 3.5, 7) - 3.5
    return f_original(np.abs(x_red))


# Нечёт периодич. продолжение ф-ии для синусного ряда Фурье
def f_odd(x):
    x_red = np.mod(x + 3.5, 7) - 3.5
    return np.sign(x_red) * f_original(np.abs(x_red))

# Коэф. общего тригонометрического ряда(из аналитики)
def a_general(n):
    return -(1 / (n * np.pi)) * (np.sin(2 * np.pi * n / 7) + np.sin(4 * np.pi * n / 7)
        + np.sin(6 * np.pi * n / 7))

# Коэффициент b_n общего ряда Фурье для f(x) = [x]
def b_general(n):
    return (1 / (n * np.pi)) * (np.cos(2 * np.pi * n / 7) + np.cos(4 * np.pi * n / 7)
        + np.cos(6 * np.pi * n / 7) - 3 * (-1) ** n)


# Коэффициенты ряда по косинусам (чет продолжение)
def a_cos(n):
    return -(2 / (n * np.pi)) * (np.sin(2 * np.pi * n / 7) + np.sin(4 * np.pi * n / 7)
        + np.sin(6 * np.pi * n / 7))

# Коэффициенты ряда по синусам (нечет продолжение)
def b_sin(n):
    return (2 / (n * np.pi)) * (np.cos(2 * np.pi * n / 7) + np.cos(4 * np.pi * n / 7)
        + np.cos(6 * np.pi * n / 7) - 3 * (-1) ** n)

# Частичная сумма общего ряда
def S_general(x, N):
    s = 9 / 14
    for n in range(1, N + 1):
        s += (a_general(n) * np.cos(2 * np.pi * n * x / 7)
            + b_general(n) * np.sin(2 * np.pi * n * x / 7))
    return s

# Частичная сумма косинусного ряда
def S_cos(x, N):
    s = 9 / 7
    for n in range(1, N + 1):
        s += a_cos(n) * np.cos(2 * np.pi * n * x / 7)
    return s

# Частичная сумма синусного ряда
def S_sin(x, N):
    s = np.zeros_like(x)
    for n in range(1, N + 1):
        s += b_sin(n) * np.sin(2 * np.pi * n * x / 7)
    return s

# Построение графиков
x = np.linspace(-7, 7, 4000)
N_values = [3, 10, 30]

for N in N_values:
    plt.figure(figsize=(10, 5))
    plt.plot(x, f_original(x), label='f(x)=[x]')
    plt.plot(x, S_general(x, N), label=f'Общий ряд, N={N}')

    plt.grid(True)
    plt.legend()
    plt.savefig(f'general_{N}.png')
    plt.close()

    # Косинусный ряд
    plt.figure(figsize=(10, 5))
    plt.plot(x, f_even(x), label='Четное продолжение')
    plt.plot(x, S_cos(x, N), label=f'Косинусный ряд, N={N}')

    plt.grid(True)
    plt.legend()
    plt.savefig(f'cos_{N}.png')
    plt.close()

    # Синусный ряд
    plt.figure(figsize=(10, 5))
    plt.plot(x, f_odd(x), label='Нечетное продолжение')
    plt.plot(x, S_sin(x, N), label=f'Синусный ряд, N={N}')

    plt.grid(True)
    plt.legend()
    plt.savefig(f'sin_{N}.png')
    plt.close()