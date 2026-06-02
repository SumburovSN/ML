"""
На ввод подается tuples: group_id, metrics, delta разделенные (;)
01, 001, 10; 01, 001, -5; 01, 001, 0; 01, 002, 0; 01, 002, 20; 02, 002, 30; 02, 002, 20;
Нужно: сгруппировать group_id + metrics и по каждой группе найти сумму delta и среднее
"""

def read_input(line: str) -> list:
    return line.split('/n')

line_input = ("01, 001, 10; 01, 001, -5; 01, 001, 0; 01, 002, 0; 01, 002, 20; 02, 002, 30; 02, 002, 20; /n"
              "01, 002, 40; 01, 002, -15; 02, 001, 30; 02, 001, 10; 01, 002, 20; 02, 002, 30; 02, 002, 20;")

def solve():
    lines = read_input(line_input)
    data = []
    for line in lines:
        triples = line.split(';')
        for triple in triples:
            raw_set = triple.split(',')
            if len(raw_set) == 3:
                data.append([raw_set[0].strip() + '_' + raw_set[1].strip(), int(raw_set[2])])
    # print(len(data), data)

    structured_data = {}
    for pair in data:
        if pair[0] not in structured_data:
            structured_data[pair[0]] = [1, pair[1]]
        else:
            structured_data[pair[0]][0] += 1
            structured_data[pair[0]][1] += pair[1]
    for value in structured_data.values():
        value.append(value[1] / value[0])

    print(len(structured_data), structured_data)


# solve()

line_input = ("01, 001, 10; 01, 001, -5; 01, 001, 0; 01, 002, 0; 01, 002, 20; 02, 002, 30; 02, 002, 20; \n"
              "01, 002, 40; 01, 002, -15; 02, 001, 30; 02, 001, 10; 01, 002, 20; 02, 002, 30; 02, 002, 20;")


def solve_pure_python(text: str):
    # Унифицируем разделители строк и делим всю строку по ';' за один проход
    raw_triples = text.replace('\n', ';').replace('/n', ';').split(';')

    # Обычный словарь для агрегации
    structured_data = {}

    for triple in raw_triples:
        parts = triple.split(',')
        if len(parts) != 3:
            continue

        # Очищаем от пробелов и сразу распаковываем
        group_id = parts[0].strip()
        metric = parts[1].strip()
        delta = int(parts[2])

        # Кортеж в качестве ключа быстрее, чем склейка строк
        key = (group_id, metric)

        # Метод dict.get() заменяет if/else блок и работает на уровне C-кода Python
        # Если ключа нет, вернет [0, 0] (сумма, счетчик)
        stats = structured_data.get(key, [0, 0])
        stats[0] += delta
        stats[1] += 1
        structured_data[key] = stats

    # Считаем среднее на лету при выводе или формировании финального результата
    final_result = {}
    for key, (total_sum, count) in structured_data.items():
        final_result[key] = {
            "sum": total_sum,
            "avg": total_sum / count
        }

    print(final_result)


# solve_pure_python(line_input)


my_dict = {}
stats = my_dict.get((1, 2), [0, 0])
stats[0] += 10
stats[1] += -20
my_dict[(1, 2)] = stats
print(my_dict.keys(), my_dict.values())