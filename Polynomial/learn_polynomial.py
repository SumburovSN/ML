from numpy.polynomial import Polynomial as P
from sympy import symbols, div, Symbol, solve
from numpy import roots as Roots

# p1 = P([1, 2, 1]) # x^2 + 2x + 1
# p2 = P([1, 1])    # x + 1
#
# # Деление (возвращает частное и остаток)
# quo, rem = divmod(p1, p2)
# print(f"Частное: {quo}, Остаток: {rem}")

p1 = P([8, -5, 3, 2]) # 2x^3 + 3x^2 - 5x + 8
p2 = P([7, 3, 1, 0])    # x^2 + 3x + 7

# Деление (возвращает частное и остаток)
quo, rem = divmod(p1, p2)
print(f"Частное: {quo}, Остаток: {rem}")

# 1. Определяем символ (переменную)
x = symbols('x')

# 2. Задаем многочлены
P = 2*x**3 + 3*x**2 - 5*x + 8  # Что делим
Q = x**2 + 3*x + 7           # На что делим

# 3. Делим (возвращает кортеж: частное и остаток)
quo, rem = div(P, Q)

print(f"Частное: {quo}") # x + 1
print(f"Остаток: {rem}") # 0

x = Symbol('x')
# Задаем трехчлен: x^2 + x + 1 (D = -3)
poly = x**2 + x + 1

# Находим корни
roots = solve(poly, x)

print(f"Корни: {roots}")
# Результат: [-1/2 - sqrt(3)*I/2, -1/2 + sqrt(3)*I/2]


# Коэффициенты [a, b, c] для ax^2 + bx + c
coeffs = [1, 1, 1]

# Находим корни
roots = Roots(coeffs)

print(f"Корни: {roots}")
# Результат: [-0.5+0.8660254j, -0.5-0.8660254j]

x = Symbol('x')
poly = x**3 - x**2 + x - 1
roots = solve(poly, x)

print(roots) # Результат: [1, -I, I]

# Коэффициенты для x^3 - x^2 + x - 1
# Это [1*x^3, -1*x^2, 1*x, -1]
coeffs = [1, -1, 1, -1]
roots = Roots(coeffs)

print(roots) # Результат: [1.+0.j, 0.+1.j, 0.-1.j]