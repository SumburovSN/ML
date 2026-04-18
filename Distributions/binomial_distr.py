import math
from scipy.stats import binom
from scipy.special import comb
import numpy as np
import matplotlib.pyplot as plt

# Вероятность 5 успехов из 10 при p=0.5
prob = binom.pmf(k=5, n=10, p=0.5)
print(prob)

n, p = 10, 0.5
x = np.arange(0, n + 1)
y = binom.cdf(x, n, p)

# # 'where=post' делает скачок в точке значения, что соответствует определению F(x)
# plt.step(x, y, where='post', label='F(x)', color='blue', linewidth=2)
#
# # Добавляем точки для наглядности
# plt.scatter(x, y, color='lightblue', s=30)
#
# plt.title("Функция распределения (лесенка)")
# plt.xlabel("Значение случайной величины")
# plt.ylabel("Вероятность P(X <= x)")
# plt.grid(True, linestyle='--', alpha=0.6)
# plt.show()

# Распределение числа бракованных деталей в выборке из 3
# Партия 10 деталей, 2 из которых бракованные
f = []
for i in range(0, 3):
    f.append(comb(2, i) * comb(8, 3-i) / comb(10, 3))
    print(i, f[i])

for i in range(len(f)):
    if i > 0:
        f[i] = f[i] + f[i-1]
print(f)

# x = np.arange(0, 3)
# y = np.array(f)
# plt.step(x, y, where='post', label='F(x)', color='blue', linewidth=2)
# plt.scatter(x, y, color='lightblue', s=30)
#
# plt.title("Функция распределения (лесенка)")
# plt.xlabel("Значение случайной величины")
# plt.ylabel("Вероятность P(X <= x)")
# plt.grid(True, linestyle='--', alpha=0.6)
# plt.show()

# Вероятность выпадения 2 очков на 2 костях из 3 при 15 бросаниях
# p = C(3, 2) * (1/6)^2 * (5/6)
p = comb(3, 2) * math.pow(1/6, 2) * 5/6
print(p, comb(3, 2), math.pow(1/6, 2))
f = []
for k in range(0, 16):
    f.append(binom.cdf(k=k, n=15, p=p))
print(f)

x = np.arange(0, 16)
y = np.array(f)
plt.step(x, y, where='post', label='F(x)', color='blue', linewidth=2)
plt.scatter(x, y, color='lightblue', s=30)

plt.title("Функция распределения (лесенка)")
plt.xlabel("Значение случайной величины")
plt.ylabel("Вероятность P(X <= x)")
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()