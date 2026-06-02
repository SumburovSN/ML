"""
Дано: 2 красных, 2 зеленых, 2 синих шара
Найти: вероятность, что зеленым будет третий.
"""

# Вероятность 2 не зеленых шаров = C(4, 2) / C(6, 2)
# C(6, 2) = 6! / (2! * 4!)
c_6_2 = 5 * 6 / 2
# C(4, 2) = 4! / (2! * 2!)
c_4_2 = 3 * 4 / 2
# Then
prob_2_not_green = c_4_2 / c_6_2

# Вероятность зеленого шара из оставшихся 4, 2 из которых зеленые = 2 / 4
prob_1_green = 2 / 4

prob_third_green = prob_2_not_green * prob_1_green
print(f"вероятность, что зеленым будет третий шар, если 2 красных, 2 зеленых, 2 синих РАВНА {prob_third_green}")

import itertools

# Сочетания 2 красных, 2 зеленых, 2 синих шара из 6 по 3
items = ['r', 'r', 'g', 'g', 'b', 'b']
combinations = list(itertools.permutations(items, 3))
print(combinations)

all_combinations = len(combinations)
print(all_combinations)

favorite = 0
for comb in combinations:
    if comb[0] != 'g' and comb[1] != 'g' and comb[2] == 'g':
        favorite += 1

print(f"{favorite} / {all_combinations} = {favorite / all_combinations}")

"""
Чтобы быть уверенным на 100%, давай перепроверим расчет через классическое дерево вероятностей (без комбинаторики):
Первый шар НЕ зеленый: из 6 шагов нам подходят 4 (2 красных + 2 синих). Вероятность = \(4/6 = 2/3\).
Второй шар НЕ зеленый: осталось 5 шагов, из них не зеленых осталось 3. Вероятность = \(3/5\).
Третий шар ЗЕЛЕНЫЙ: осталось 4 шара, из них 2 зеленых. Вероятность = \(2/4 = 1/2\).
Перемножаем вероятности зависимых событий:
\(\frac{2}{3}\times \frac{3}{5}\times \frac{1}{2}=\frac{2\times 3\times 1}{3\times 5\times 2}=\frac{6}{30}=\frac{1}{5}=20\%\)
"""