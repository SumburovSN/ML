import random


def prime_factors_initial(n: int, factors: list[int]) -> list[int]:
    for i in range(2, n//2+1):
        if n % i == 0:
            factors.append(i)
            return prime_factors_initial(n // i, factors)
    factors.append(n)
    return factors


def get_factors(n, factors):
    for i in range(2, int(pow(n, 0.5)) + 1):
        if n % i == 0:
            factors.append(i)
            return get_factors(n//i, factors)
    factors.append(n)
    return factors

# O(√n / log n)
# def prime_factors(n: int) -> list[int]:
#     factors = []
#     # Убираем все двойки
#     while n % 2 == 0:
#         factors.append(2)
#         n //= 2
#
#     # Убираем все тройки
#     while n % 3 == 0:
#         factors.append(3)
#         n //= 3
#
#     # Теперь проверяем только числа вида 6k ± 1
#     i = 5
#     while i * i <= n:
#         while n % i == 0:
#             factors.append(i)
#             n //= i
#         while n % (i + 2) == 0:
#             factors.append(i + 2)
#             n //= (i + 2)
#         i += 6
#
#     # Если осталось число > 1 — это тоже простой множитель
#     if n > 1:
#         factors.append(n)
#
#     return factors


def prime_factors(n: int) -> list[int]:
    factors = []
    while n % 2 == 0:
        factors.append(2)
        n //= 2
    while n % 3 == 0:
        factors.append(3)
        n //= 3

    # Теперь проверяем только числа вида 6k ± 1
    i = 5
    while i * i <= n:
        while n % i == 0:
            factors.append(i)
            n //= i
        while n % (i + 2) == 0:
            factors.append(i + 2)
            n //= (i + 2)
        i += 6

    if n > 1:
        factors.append(n)

    return factors


n = 100100

print(prime_factors_initial(n, []))
print(get_factors(n, []))
print(prime_factors(n))

data_raw = (random.randint(1, 100) for _ in range(100))
data_to_insert = []
for data in data_to_insert:
    data_to_insert.append((data))
    print(type(data), data)
