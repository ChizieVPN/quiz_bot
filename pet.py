# определение класса Pet для описания домашнего питомца
class Pet:
    # конструктор класса для задания начальных характеристик
    def __init__(self, name, species, age, satiety=50, mood=50):
        self.name = name        # имя питомца
        self.species = species  # вид животного
        self.age = age          # возраст
        # ограничиваем начальные значения сытости и настроения от 0 до 100
        self.satiety = max(0, min(100, satiety))
        self.mood = max(0, min(100, mood))

    # метод для кормления питомца (увеличивает сытость на 20, но не выше 100)
    def eat(self):
        self.satiety = min(100, self.satiety + 20)
        print(f"🍲 {self.name} ({self.species}) поел(а). Текущая сытость: {self.satiety}.")

    # метод для игры с питомцем (уменьшает сытость на 10 и повышает настроение на 15)
    def play(self):
        self.satiety = max(0, self.satiety - 10)
        self.mood = min(100, self.mood + 15)
        print(f"🎾 {self.name} ({self.species}) поиграл(а). Сытость: {self.satiety}, настроение: {self.mood}.")

    # метод для вывода текущей информации о питомце
    def show_info(self):
        print(f"Питомец: {self.name} | Вид: {self.species} | Возраст: {self.age} | "
              f"Сытость: {self.satiety}/100 | Настроение: {self.mood}/100")


# создание трёх питомцев разных видов
pet1 = Pet("Барсик", "Кот", 3, 60, 70)
pet2 = Pet("Рекс", "Собака", 5, 40, 80)
pet3 = Pet("Кеша", "Попугай", 2, 90, 95)

# вывод начального состояния питомцев
print("--- Питомцы в зоомагазине (начальное состояние) ---")
pet1.show_info()
pet2.show_info()
pet3.show_info()

# демонстрация работы методов eat() и play()
print("\n--- Уход за питомцами ---")
pet1.play()
pet1.eat()

pet2.eat()
pet2.eat()
pet2.play()

pet3.eat()   # сытость не превысит 100
pet3.play()  # настроение не превысит 100

# вывод итоговой информации о питомцах
print("\n--- Итоговое состояние питомцев ---")
pet1.show_info()
pet2.show_info()
pet3.show_info()
