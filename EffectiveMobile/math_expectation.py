from math import factorial


def get_arrangements(arrangements: list[str], element: str = "", source: str = "123456") -> None:
    if len(element) == 6:
        arrangements.append(element)
        return
    for digit in source:
        get_arrangements(arrangements, element + digit, source)


def get_permutations(n: int, permutations: list[list[int]], used: list[int], permutation: list[int]) -> None:
    if len(permutation) == n:
        permutations.append(permutation)
        return
    for element in range(n):
        if element in used:
            continue
        get_permutations(n, permutations, used + [element], permutation + [element])


# def get_permutations_general(n: int, permutations, used: list[int] = [], permutation: list[int] = []) -> None:
#     if len(permutation) == n:
#         permutations.append(permutation)
#         return
#     for element in range(n):
#         if element in used:
#             continue
#         get_permutations_general(n, permutations, used + [element], permutation + [element])

def get_permutations_general(source, permutations, used: list[int] = [], permutation: list[int] = []) -> None:
    if len(permutation) == len(source):
        permutations.append(permutation)
        return
    for i in range(len(source)):
        if i in used:
            continue
        get_permutations_general(source, permutations, used + [i], permutation + [source[i]])


def get_combinations_general(limit: int, elements, combinations, combination=[], left=0) -> None:
    if len(combination) == limit:
        combinations.append(combination)
        return
    for i in range(left, len(elements)):
        # Почему важно сохранять левую границу в текущей процедуре?
        left += 1
        get_combinations_general(limit, elements, combinations, combination + [elements[i]], left)


def get_combinations(limit: int, elements: list[list[int]], combinations: list[list[list[int]]], used: list[int] = [],
                     combination: list[list[int]] = []) -> None:
    if len(combination) == limit:
        combinations.append(combination)
        return
    for i in range(len(elements)):
        if i in used:
            continue
        get_combinations(limit, elements, combinations, used + [i], combination + [elements[i]])


def divide_arrangement(arrangements: list[str]) -> dict[int, int]:
    division = {}
    for element in arrangements:
        different = set()
        for digit in element:
            different.add(digit)
        if len(different) in division.keys():
            division[len(different)] += 1
        else:
            division.update({len(different): 1})
    return division


def get_expectation(division: dict[int, int]):
    expectation_sum = 0
    for key, value in division.items():
        expectation_sum += key * value
    print(expectation_sum, expectation_sum / (len(division) ** len(division)))


def get_unique_pairs(n: int, sequence: list[list[int]], left: int, pair: list[int]) -> None:
    if len(pair) == 2:
        sequence.append(pair)
    for element in range(left, n):
        get_unique_pairs(n, sequence, element + 1, pair + [element])


def get_best_in_pairs(n: int) -> list[int]:
    best = []
    for first in range(n):
        for second in range(first, n):
            if second == first:
                continue
            print(first, second, min(first, second))
            best.append(min(first, second))
    return best


def get_winners(permutations: list[list[int]]) -> list[list[int]]:
    winners = []
    for permutation in permutations:
        winner = []
        for i in range(0, len(permutation), 2):
            winner.append(min(permutation[i], permutation[i + 1]))
        winners.append(winner)
    return winners


def get_winners_amounts(winners_pairs):
    amounts = []
    for pair in winners_pairs:
        amount = 0
        for winner in pair[0]:
            if winner in pair[1]:
                amount += 1
        amounts.append(amount)
    return amounts


def get_victories_amount_in_pairs(winners_pairs):
    victories = {}
    for pair in winners_pairs:
        amount = 0
        for winner in pair[0]:
            if winner in pair[1]:
                amount += 1
        if amount in victories.keys():
            victories[amount] += 1
        else:
            victories.update({amount: 1})
    return victories


def get_winner_amount_expectation(winner_count: dict):
    for victories in winner_count.values():
        pass


if __name__ == '__main__':
    # farmers = []
    # get_arrangements(farmers)
    # print(len(farmers), 6 ** 6)
    # get_expectation(divide_arrangement(farmers))

    # for_permutations = [i for i in range(6)]
    # result = []
    # get_permutations_general(for_permutations, result)
    # print(len(result), factorial(len(for_permutations)))
    # print(result)

    # Все возможные перестановки из поваров дают поле элементраных исходов для разбиения по парам
    groups_competition = []
    get_permutations(6, groups_competition, [], [])
    print(len(groups_competition), len(str(factorial(80))))
    # print(groups_competition)

    # Из пар выбираем победителей
    winners_in_1 = get_winners(groups_competition)
    print(len(winners_in_1), factorial(len(groups_competition)))
    # print(winners_in_1)

    # Из всех победителей генерируем все возможные сочетания
    winners_group = []
    get_combinations_general(2, winners_in_1, winners_group)
    print(len(winners_group), int(factorial(len(winners_in_1)) / (factorial(2) * factorial(len(winners_in_1) - 2))))
    # print(winners_group)

    # Для каждого сочетания Из пар выбираем победителей
    # winners_in_2 = get_winners_amounts(winners_group)
    # print(len(winners_in_2))
    amounts_division = get_victories_amount_in_pairs(winners_group)
    print(amounts_division, sum(amounts_division.values()))
    winner_amount_expectation = 0
    for amount in amounts_division.keys():
        print(f'{round(amounts_division[amount] / sum(amounts_division.values()) * 100, 2)}%')
        winner_amount_expectation += amount * amounts_division[amount] / sum(amounts_division.values())
        print(amount * amounts_division[amount] / sum(amounts_division.values()))
    print(winner_amount_expectation)


    # my_combinations = []
    # get_combinations_general(5, "012345", my_combinations)
    # print(len(my_combinations), my_combinations)
