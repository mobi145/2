a = input("a: ")

try:
    number = int(a)
    print(f"Ви ввели ціле число: {number}")
except ValueError:
    print(f"Помилка '{a}' не можна конвертувати в ціле число.")