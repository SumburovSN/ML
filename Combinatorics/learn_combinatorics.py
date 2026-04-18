import itertools


# Пример: Сочетания (comb) и Перестановки (perm)
items = ['A', 'B', 'C']
comb = list(itertools.combinations(items, 2))
# [('A', 'B'), ('A', 'C'), ('B', 'C')]
print(comb)
perm = list(itertools.permutations(items, 2))
# [('A', 'B'), ('A', 'C'), ('B', 'A'), ('B', 'C'), ('C', 'A'), ('C', 'B')]
print(perm)
prod = list(itertools.product(items, repeat=2))
# [('A', 'A'), ('A', 'B'), ('A', 'C'), ('B', 'A'), ('B', 'B'), ('B', 'C'), ('C', 'A'), ('C', 'B'), ('C', 'C')]
print(prod)
comb_r = list(itertools.combinations_with_replacement(items, 2))
# [('A', 'A'), ('A', 'B'), ('A', 'C'), ('B', 'B'), ('B', 'C'), ('C', 'C')]
print(comb_r)


def defective_amount(group: tuple) -> int:
    amount = 0
    for item in group:
        if item == 'Б':
            amount += 1
    return amount

parts = ['О', 'О', 'О', 'О', 'О', 'О', 'О', 'О',  'Б', 'Б']
combinations = list(itertools.combinations(parts, 3))
print(len(combinations))

distribution = {0: 0, 1: 0, 2: 0}

for combination in combinations:
    distribution[defective_amount(combination)] += 1
print(distribution)

