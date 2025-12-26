# Guess the number game
# (c) Copyright by Radiant Mastermind
# if you want to use this code for your project - just include my name or donate via dotation-arlets in py Git profile
# https://github.com/RadiantMastermind

import random
from tkinter import *
import os

def check_guess():
    global guesses, is_running
    
    if not is_running:
        return
        
    # Получаем текст из Text виджета
    guess_text = txt.get("1.0", "end-1c").strip()  # end-1c удаляет последний символ новой строки
    
    if guess_text.isdigit():
        guess = int(guess_text)
        guesses += 1
        
        if guess < lowest_num or guess > highest_num:
            labelcounter.config(text=f"Out of range! Select a number between {lowest_num} and {highest_num}")
        elif guess < answer:
            labelcounter.config(text=f"Too low! Try again!")
        elif guess > answer:
            labelcounter.config(text=f"Too high! Try again!")
        else:
            labelcounter.config(text=f"Correct! The answer was {answer}\nNumber of guesses: {guesses}")
            is_running = False
            button.config(state="disabled")  # Отключаем кнопку после победы
    else:
        labelcounter.config(text=f"Invalid input! Please enter a number between {lowest_num} and {highest_num}")
    
    # Очищаем поле ввода после каждой попытки
    txt.delete("1.0", "end")

current_dir = os.path.dirname(os.path.abspath(__file__))
icon_path = os.path.join(current_dir, "search_8948330.gif")

window = Tk()
window.geometry("700x500")
window.title("Number Guessing Game")

# Инициализация переменных
lowest_num = 1
highest_num = 100
answer = random.randint(lowest_num, highest_num)
guesses = 0
is_running = True

print(f"Python Number Guessing Game - Answer: {answer}")  # Для отладки

# Загрузка иконки (если файл существует)
try:
    icon_image = PhotoImage(file=icon_path)
    window.iconphoto(True, icon_image)
except:
    print("Icon file not found, using default icon")

window.config(background="#202121")

# Заголовок
label = Label(
    window,
    text="NUMBER GUESSING GAME",
    font=("Arial", 22, "bold"),
    background="#202121",
    fg="#ffffff",
    pady=20,
)
label.pack()

# Инструкция
instruction = Label(
    window,
    text=f"Guess a number between {lowest_num} and {highest_num}",
    font=("Arial", 14),
    background="#202121",
    fg="#ffffff",
    pady=10,
)
instruction.pack()

# Поле для ввода
txt = Text(window, height=2, width=30, font=("Arial", 14))
txt.pack(pady=10)

# Метка для отображения результата
labelcounter = Label(
    window, 
    text="Enter your guess above and click 'Check Guess'",
    font=("Arial", 14),
    background="#202121",
    fg="#ffffff",
    pady=20,
    wraplength=600  # Перенос текста
)
labelcounter.pack()

# Кнопка для проверки
button = Button(
    window, 
    text="Check Guess",
    command=check_guess,
    font=("Arial", 16, "bold"),
    background="#0eeedb",
    fg="#202121",
    pady=10,
    padx=20,
    border=0,
    activebackground="#7affff",
    activeforeground="#202121",
)
button.pack(pady=20)

# Подсказка для пользователя
hint = Label(
    window,
    text="Tip: Enter a number and press the button",
    font=("Arial", 10),
    background="#202121",
    fg="#888888",
)
hint.pack()

# ВАЖНО: УБЕРИТЕ ВЕСЬ КОД ОТСЮДА ДО window.mainloop()

window.mainloop()  # Только эта строка должна быть здесь