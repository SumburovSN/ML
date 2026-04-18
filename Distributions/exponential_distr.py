from scipy.stats import expon
import matplotlib.pyplot as plt
import numpy as np

# Допустим, в среднем событие происходит раз в 2 минуты (lambda = 0.5)
avg_time = 2  # это наш scale

# Вероятность, что событие произойдет в первые 3 минуты (CDF)
prob_3 = expon.cdf(3, scale=avg_time)

# Плотность вероятности в точке 2 минуты (PDF)
density_2 = expon.pdf(2, scale=avg_time)

print(f"Вероятность ожидания < 3 мин: {prob_3:.4f}")
print(f"Плотность вероятности в точке 2 минуты: {prob_3:.4f}")

# Задача 4.32
# Длительность времени X безотказной работы lam = 0.02 час(^-1)
# Расчет за 100 часов
avg_time = .02 * 100

# p выхода из строя
prob_1 = expon.cdf(1, scale=1/avg_time)

print(f"Вероятность выхода из строя при avg_time {avg_time}: {prob_1:.4f}")

# p исправной работы
prob_0 = expon.sf(1, scale=1/avg_time)
print(f"Вероятность исправной работы при avg_time {avg_time}: {prob_0:.4f}")


x = np.linspace(0, 10, 100)
y = expon.pdf(x, scale=2)

plt.plot(x, y, label='scale=2 (lambda=0.5)', color='red')
plt.fill_between(x, y, alpha=0.2, color='red') # Закрасим область под графиком

plt.title("Экспоненциальное распределение (PDF)")
plt.xlabel("Время ожидания")
plt.ylabel("Плотность")
plt.legend()
plt.show()