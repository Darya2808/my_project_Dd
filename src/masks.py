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

# Пример работы функций маскировки номера карты

input_card_number = "2200486975594884"
masked_out_card = get_mask_card_number(input_card_number)

# Вывод результата
print(f"Исходный номер карты: {input_card_number}")
print(f"Маскировка номера карты: {masked_out_card}")

# Пример работы функций маскировки номера счета
input_account_number = "25256698223456298722"
masked_out_account = get_mask_account(input_account_number)

# Вывод результата
print(f"Счет {input_account_number}")
print(f"{masked_out_account}")

