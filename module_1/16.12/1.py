users = {
    "Олена": "дорослі",
    "Максим": "підлітки",
    "Софія": "діти",
    "Андрій": "дорослі",
}
name = input("Введіть ім'я користувача: ")
age_group = users.get(name)
#HelloWorld!("print")
if age_group:
    print(f"Вікова група для {name}: {age_group}")
else:
    print(f"Користувача з імям '{name}' не знайдено.")