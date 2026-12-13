print("Добро пожаловать в викторину! Ответьте на 5 вопросов.\n")

questions = [
    {
        "question": "1. Какая функция в Python выводит текст на экран?",
        "answer": "print"
    },
    {
        "question": "2. Какой тип данных используется для хранения целых чисел в Python?",
        "answer": "int"
    },
    {
        "question": "3. С помощью какого ключевого слова объявляется функция в Python?",
        "answer": "def"
    },
    {
        "question": "4. Какая команда инициализирует новый локальный Git-репозиторий?",
        "answer": "git init"
    },
    {
        "question": "5. Как называется облачный сервис для хранения Git-репозиториев из нашего задания?",
        "answer": "github"
    }
]

score = 0

for item in questions:
    print(item["question"])
    user_answer = input("Ваш ответ: ").strip().lower()
    
    if user_answer == item["answer"]:
        print("✅ Правильно!\n")
        score += 1
    else:
        print(f"❌ Неправильно! Правильный ответ: {item['answer']}\n")

print(f"Викторина окончена! Количество правильных ответов: {score} из {len(questions)}.")
