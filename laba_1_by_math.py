import numpy as np
import matplotlib.pyplot as plt
from scipy import interpolate
from scipy.integrate import quad

# Сплайн
x = np.array([0.0, 0.2, 0.5, 0.7, 1.0, 1.3, 1.7, 2.0])

f = np.array([1.0, 1.1487, 1.4142, 1.6245, 2.0000, 2.4623, 3.2490, 4.0000])
spline = interpolate.UnivariateSpline(x, f)  # Создание сплайн-функции
xs = np.linspace(0, 2, 100)  # Сглаживание


# Лагранж
def lagrange_poly(x, y, x_val):
    n = len(x)
    result = 0
    for i in range(n):  # Для каждого узла
        term = y[i]  # Начинаем с y[i]
        for j in range(n):  # Умножаем на все множители
            if j != i:  # Кроме самого себя
                term *= (x_val - x[j]) / (x[i] - x[j])
        result += term
    return result


def F_spline(xi):
    return spline(xi) + 5 * xi - 3


def F_largange(xi):

    return lagrange_poly(x, f, xi) + 5 * xi - 3


def bisection(func, a, b):

    while (b - a) > 0.0001:
        # Находим середину отрезка
        c = (a + b) / 2
        if func(c) == 0:
            return c
        # Определяем, в какой половине искать дальше
        if func(a) * func(c) < 0:
            # Корень в левой половине
            b = c
        else:
            # Корень в правой половине
            a = c
    final_x = (a + b) / 2

    return final_x


# ДОБАВЛЕНО: функция для вычисления интеграла
def pseudo_quanc8(func):
    """Вычисление интеграла от 0 до 2."""
    integral = quad(func, 0, 2, limit=30)
    return integral


# ДОБАВЛЕНО: функции для интерполяции (только f(x))
def f_spline(xi):
    return spline(xi)


def f_lagrange(xi):
    return lagrange_poly(x, f, xi)


print("\n" + "=" * 70)
print("Метод бисекции")
print("=" * 70)

print(f"{'x':>18} | {'ЛАГРАНЖ':>20} | {'Сплайн':>20} | {'РАЗНИЦА':>20}")
for i in range(1, 8):
    print(
        f"Отрезок {x[i-1]} до {x[i]:>2.1f} | {bisection(F_largange, x[i-1], x[i]):>20.16f} | {bisection(F_spline, x[i-1], x[i]):>20.16f} | {abs(bisection(F_largange, x[i-1], x[i]) - bisection(F_spline, x[i-1], x[i])):>20.16f}"
    )
print("-" * 70)
print(
    f"Отрезок {0} до {2:>2.1f}   | {bisection(F_largange, 0, 2):>20.16f} | {bisection(F_spline, 0, 2):>20.16f} | {abs(bisection(F_largange, 0, 2) - bisection(F_spline, 0, 2)):>20.16f}"
)


print("\n" + "=" * 70)
print("интерполирующие функции ")
print("=" * 70)

print(f"{'x':>5} | {'F':>20} | {'ЛАГРАНЖ':>20} | {'Сплайн':>20} | {'РАЗНИЦА':>20}")
for i in range(0, 8):
    print(
        f"{x[i]:>5.1f} | {f[i]+5*x[i]-3:>20.16f} | {F_largange(x[i]):>20.16f} | {F_spline(x[i]):>20.16f} | {abs(F_largange(x[i])-F_spline(x[i])):>20.16f}"
    )

# ДОБАВЛЕНО: вычисление и сравнение интегралов
print("\n" + "=" * 70)
print("ВЫЧИСЛЕНИЕ ИНТЕГРАЛОВ ОТ ИНТЕРПОЛИРУЮЩИХ ФУНКЦИЙ")
print("=" * 70)

# Вычисление интегралов
result_lagrange, error_lagrange = pseudo_quanc8(f_lagrange)
result_spline, error_spline = pseudo_quanc8(f_spline)

print(
    f"\nПолином ЛАГРАНЖА: ∫ f(x) dx = {result_lagrange:.10f} (погрешность: {error_lagrange})"
)
print(
    f"Кубический СПЛАЙН: ∫ f(x) dx = {result_spline:.10f} (погрешность: {error_spline})"
)
print(f"\nРАЗНИЦА МЕЖДУ ИНТЕГРАЛАМИ: {abs(result_lagrange - result_spline)}")

# Графики
# Два графика рядом
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
# Сплайн
ax1.plot(x, f, "ro", ms=5)
ax1.plot(xs, spline(xs), "g", lw=2)
ax1.set_title("Сплайн-интерполяция")

# Лагранж
ax2.set_title("Полином Лагранжа")
ax2.plot(x, f, "ro", ms=5)
y_lagrange = [lagrange_poly(x, f, xi) for xi in xs]
ax2.plot(xs, y_lagrange, "b", lw=2)

plt.show()
