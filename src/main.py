import widget
# Пример работы функций маскировки номера карты

input_card_type = "Visa Platinum"
input_card_number = "2200486975594884"
masked_out_card = widget.get_mask_card_number(input_card_number)

# Вывод результата
print(f"Исходный номер карты: {input_card_type} {input_card_number}")
print(f"Маскировка номера карты: {input_card_type} {masked_out_card}")

# Пример работы функций маскировки номера счета
input_account_number = "25256698223456298722"
masked_out_account = widget.get_mask_account(input_account_number)

# Вывод результата
print(f"Счет {input_account_number}")
print(f"{masked_out_account}")
