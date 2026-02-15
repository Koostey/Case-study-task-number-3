
def sum_negative_between_max_min(lst):
    # Ищем минимальное и максимальное значение в списке
    min_val = min(lst)
    max_val = max(lst)

    # Индексы минимального и максимального значений
    min_idx = lst.index(min_val)
    max_idx = lst.index(max_val)

    # Определяем диапазон индексов между минимумом и максимумом
    if min_idx > max_idx:
        start, end = max_idx + 1, min_idx
    else:
        start, end = min_idx + 1, max_idx

    # Суммируем отрицательные числа в заданном диапазоне
    negative_sum = sum(x for x in lst[start:end] if x < 0)

    return negative_sum


# Пример использования
numbers = [-5, -2, -4, 10, -1]
result = sum_negative_between_max_min(numbers)
print("Сумма отрицательных элементов:", result)