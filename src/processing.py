from datetime import datetime


def filter_by_state(operations, state='EXECUTED') -> list:

    """
    Функция фильтрует список операций по состоянию.
    :param operations: Список словарей, содержащих операции.
    :param state: Строка состояния (по умолчанию 'EXECUTED')
    :return: Новый список, включающий только подходящие операции.
    """
    filtered_operations = [
        operation for operation in operations
        if operation.get('state') == state
    ]
    return filtered_operations


def sort_by_date(operations, ascending=False) -> list:
    """
    Функция сортирует список операции по дате.
    :param operations: Список словарей, содержащих операции.
    :param ascending: Порядок сортировки (True — возрастающая, False — убывающая)
    :return: Отсортированный список операций.
    """
    sorted_operations = sorted(
        operations,
        key=lambda x: datetime.strptime(x['date'], '%Y-%m-%dT%H:%M:%S.%f'),
        reverse=not ascending
    )
    return sorted_operations

    """
     проверка работы функций
     """

transactions = [{'id': 41428829, 'state': 'EXECUTED', 'date': '2019-07-03T18:35:29.512364'},
                {'id': 939719570, 'state': 'EXECUTED', 'date': '2018-06-30T02:08:58.425572'},
                {'id': 594226727, 'state': 'CANCELED', 'date': '2018-09-12T21:27:25.241689'},
                {'id': 615064591, 'state': 'CANCELED', 'date': '2018-10-14T08:21:33.419441'}]

executed_transactions = filter_by_state(transactions)
canceled_transactions = filter_by_state(transactions, state='CANCELED')

print(executed_transactions)
print(canceled_transactions)

sorted_transactions_descending = sort_by_date(transactions)
sorted_transactions_ascending = sort_by_date(transactions, ascending=True)

print(sorted_transactions_descending)
print(sorted_transactions_ascending)
