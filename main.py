# print("Моя первая программа!")

# x = 10
# y = 5

# total = x + y
# print(f"Сумма: {total}")

# import requests

# # Отправляем запрос на главную страницу Google
# response = requests.get("https://www.google.com")

# # Печатаем статус ответа (200 = успех)
# print(f"Статус ответа: {response.status_code}")

# # Печатаем длину полученного HTML-кода
# print(f"Длина HTML-кода: {len(response.text)} символов")


# def calculate_sum(a, b):
#     return a + b

# import requests

# response = requests.get("https://www.google.com")
# print(f"Статус ответа: {response.status_code}")
# print(f"Длина HTML-кода: {len(response.text)} символов")

# def check_guess(secret, guess):
#     """Сравнивает догадку с загаданным числом"""
#     if guess < secret:
#         return "Слишком мало"
#     elif guess > secret:
#         return "Слишком много"
#     else:
#         return "Угадал!"

# main.py
# import datetime

# print("Моя первая программа!")

# # Добавляем вывод текущей даты и времени
# current_time = datetime.datetime.now()
# print(f"Текущая дата и время: {current_time}")

# # Форматированный вывод
# print(f"Сегодня: {current_time.strftime('%d.%m.%Y')}")
# print(f"Время: {current_time.strftime('%H:%M:%S')}")



# main.py (экспериментальная версия)
import datetime

# Эксперимент: ВСЕ ВЫВОДИТЬ ЗАГЛАВНЫМИ БУКВАМИ
print("МОЯ ПЕРВАЯ ПРОГРАММА!".upper())

current_time = datetime.datetime.now()
print(f"ТЕКУЩАЯ ДАТА И ВРЕМЯ: {current_time}".upper())

# Дополнительный эксперимент
print("=" * 50)
print("ЭКСПЕРИМЕНТАЛЬНАЯ ВЕРСИЯ".center(50))
print("=" * 50)