import tkinter as tk
import random

# Список интересных фактов
facts = [
    "Бананы радиоактивны и излучают небольшое количество гамма-излучения.",
    "Человек может обойтись без пищи до 2 месяцев, а без воды — всего несколько дней.",
    "Голубые киты ежедневно потребляют около 4 тонн пищи.",
    "Пчёлы могут распознавать лица людей.",
    "Существует более 600 видов бананов, а не только один."
]

# Ссылка на GitHub репозиторий (замените на свои данные)
git_hub = "https://github.com/ваш_логин/ваш_репозиторий"

# Функция, которая показывает случайный факт
def show_fact():
    """Выбирает случайный факт из списка и обновляет метку"""
    random_fact = random.choice(facts)
    fact_label.config(text=random_fact)

# Создаём главное окно
window = tk.Tk()
window.title("Генератор случайных фактов")
window.geometry("500x200")
window.resizable(False, False)

# Метка для вывода факта
fact_label = tk.Label(
    window,
    text="Нажмите кнопку, чтобы увидеть факт",
    font=("Arial", 11),
    wraplength=450,
    justify="center"
)
fact_label.pack(pady=30)

# Кнопка "Показать факт"
button = tk.Button(
    window,
    text="Показать факт",
    font=("Arial", 12),
    command=show_fact
)
button.pack(pady=10)

# Запуск главного цикла
window.mainloop()
