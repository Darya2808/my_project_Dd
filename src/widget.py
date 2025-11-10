import re

def get_mask_card_number(card_number: str) -> str:

    """      Функция, маскирующая номер карты,
       показывающая только первые 6
       и последние 4 цифры
       """
    if len(card_number) == 16:
        masked_card = card_number[:4] + " " + card_number[4:6] + "**" + " **** " + card_number[-4:]
        # Маскируем номер карты
        return f"{masked_card}"

    raise ValueError(" Номер карты должен содержать 16 цифр")

def get_mask_account(account_number: str) -> str:

    """
     Функция маскировки номера счета,
     отображает последние 4 цифры
     """

    if len(account_number) != 20:     # Проверка длины номера счета

        raise ValueError(" Номер счета должен содержать 20 цифр")

    masked_account = "**" + account_number[-4:]    # Маскируем номер счета
    return f"{masked_account}"


def mask_account_card(account_number: str) -> str:
    """
    Функция принимает строку формата 'Тип платежного средства Номер',
    например: 'Счет 12345678912345678912', 'Visa Platinum 7000792289606361'.
    Возвращает строку с замаскированными номерами и названием типа.
    """
    # Отделяем текстовую часть (тип) и числовую часть (номер)
    matches = re.search(r'(.*)\s+(\d+)', account_number)

    if not matches:
        raise ValueError(f"Ошибка распознавания введённых данных '{account_number}'.")

    type_part = matches.group(1).strip()
    number_part = matches.group(2).strip()

    # Выбираем нужную функцию маскирования в зависимости от типа
    if type_part.lower().startswith('счет'):
        masked_value = get_mask_account(number_part)
    elif len(number_part) == 16 and number_part.isdigit():
        masked_value = get_mask_card_number(number_part)
    else:
        raise ValueError(f"Невозможно определить тип платежного средства: '{type_part}', '{number_part}'.")

    return f"{type_part} {masked_value}".strip()


# Тестируем функцию
if __name__ == "__main__":
    print(mask_account_card("Счет 12345678912345678912"))
    # Выход: Счет 1234 ************ 8912

    print(mask_account_card("Visa Platinum 7000792289606361"))
    # Выход: Visa Platinum 700079******6361

    print(mask_account_card("MasterCard 5432123456789012"))
    # Выход: MasterCard 543212******9012








from datetime import datetime
def get_date(date_str: str) -> str:
    """
    Функция, преобразующая дату из формата "2024-03-11T02:26:18.671407" в формат "дд.мм.гггг".
    """
    # Преобразуем строку в объект datetime
    date_obj = datetime.strptime(date_str, "%Y-%m-%dT%H:%M:%S.%f")

    # Форматируем дату в нужный формат
    formatted_date = date_obj.strftime("%d.%m.%Y")

    return formatted_date

# Тестирование функции get_date
print(get_date("2024-03-11T02:26:18.671407"))