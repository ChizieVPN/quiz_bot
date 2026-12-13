phone_book = {
    "Анна": "+7 900 123-45-67",
    "Иван": "+7 901 987-65-43",
    "Михаил": "+7 922 555-33-22"
}
print("Телефонная книга:")
for name in phone_book:
    print(name)
print()
new_name = input("Введите имя: ").strip()
new_phone = input("Телефон: ").strip()
phone_book[new_name] = new_phone
print()
search_name = input("Введите имя: ").strip()
if search_name in phone_book:
    print(f"Телефон: {phone_book[search_name]}")
else:
    print("Указанного имени нет в телефонной книге.")
