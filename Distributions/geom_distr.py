from scipy.stats import geom

p = 0.2  # Вероятность успеха в одном испытании (например, 20%)

# 1. Вероятность успеха ровно на 3-й попытке
print(f"PMF (k=3): {geom.pmf(3, p):.4f}")

# 2. Вероятность успеха в пределах первых 3-х попыток
print(f"CDF (k=3): {geom.cdf(3, p):.4f}")

# 3. Среднее и дисперсия
mean, var = geom.stats(p, moments='mv')
print(f"Среднее: {mean}, Дисперсия: {var}")

# 4. Генерация 5 случайных значений
print(f"Случайные попытки: {geom.rvs(p, size=5)}")

p = .6
q = 1 - p

for k in range(0, 11):
    print(f"Функция распределения CDF для p = {p} (k={k}): {geom.cdf(k, q):.5f}")
