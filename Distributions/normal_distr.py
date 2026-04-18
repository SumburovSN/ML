from scipy.stats import norm
import numpy as np

# mu, sigma = 175, 7  # Например, рост людей со средним 175 см и отклонением 7 см
#
# # 1. Вероятность, что человек ниже 160 см: P(X < 160)
# prob_under_160 = norm.cdf(160, loc=mu, scale=sigma)
#
# # 2. Вероятность, что рост от 170 до 180 см: P(170 < X < 180)
# prob_between = norm.cdf(180, mu, sigma) - norm.cdf(170, mu, sigma)
#
# print(f"Вероятность < 160 см: {prob_under_160:.4f}")
# print(f"Вероятность 170-180 см: {prob_between:.4f}")


# Задача 4.33
mu, sigma = 2, 1

# Вероятность попадания в интервал (1, 5)
prob_between_1_5 = norm.cdf(5, mu, sigma) - norm.cdf(1, mu, sigma)

print(f"Вероятность попадания в интервал (1, 5): {prob_between_1_5:.4f}")


# Задача 4.34
mu, sigma = 4, 1

# Вероятность попадания в интервал (6, 8)
prob_between_6_8 = norm.cdf(8, mu, sigma) - norm.cdf(6, mu, sigma)

print(f"Вероятность попадания в интервал (6, 8): {prob_between_6_8:.4f}")


# Задача 4.35
# Вероятность попадания в интервал (m - 4sig, m)
# x = (a - mu) / sigma

x2, x1 = 4, 0

# Значение интеграла Лапласа
phi0_1 = norm.cdf(x1) - 0.5
phi0_2 = norm.cdf(x2) - 0.5

print(f"Ф0({x1:.2f}) = {phi0_1:.4f}")
print(f"Ф0({x2:.2f}) = {phi0_2:.4f}")
print(f" Вероятность попадания в интервал (m - 4sig, m): {phi0_2 - phi0_1:.4f}")