def get_mask_card_number(card_number: str) -> str:
    """
        Функция, маскирующая номер карты/счета.
        Принимает на вход строку формата Visa Platinum 7000792289606361 или 73654108430135874305.
        Возвращает строку с замаскированным номером.
        """
    # Разделяем строку на тип карты/счета и номер
    parts = card_number.split()
    if len(parts) == 2:
        card_type, card_num = parts
    else:
        card_num = card_number
        card_type = ""

    """
     Функция, маскирующая номер карты,
     показывающая только первые 6
     и последние 4 цифры
     """

    if len(card_number) != 16:

        raise ValueError(" Номер карты должен содержать 16 цифр")

    masked_card = card_number[:4] + " " + card_number[4:6] + "**" + " **** " + card_number[-4:]
    # Маскируем номер карты
    return f"{card_type} {masked_card}"


def get_mask_account(account_number: str) -> str:
    """
        Функция, маскирующая номер счета.
        Принимает на вход строку формата Счет 73654108430135874305.
        Возвращает строку с замаскированным номером.
        """
    # Разделяем строку на тип карты/счета и номер
    parts = account_number.split()
    if len(parts) == 2:
        account_type, account_num = parts
    else:
        account_num = account_number
        account_type = "Счет"

    """
     Функция маскировки номера счета,
     отображает последние 4 цифры
     """

    if len(account_number) != 20:     # Проверка длины номера счета

        raise ValueError(" Номер счета должен содержать 20 цифр")

    masked_account = "**" + account_number[-4:]    # Маскируем номер счета
    return f"{account_type}: {masked_account}"

# Пример работы функций маскировки номера карты

input_card_type = "Visa Platinum"
input_card_number = "2200486975594884"
masked_out_card = get_mask_card_number(input_card_number)

# Вывод результата
print(f"Исходный номер карты: {input_card_type} {input_card_number}")
print(f"Маскировка номера карты: {input_card_type} {masked_out_card}")

# Пример работы функций маскировки номера счета
input_account_number = "25256698223456298722"
masked_out_account = get_mask_account(input_account_number)

# Вывод результата
print(f"Счет {input_account_number}")
print(f"{masked_out_account}")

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