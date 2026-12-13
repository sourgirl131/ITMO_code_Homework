# Создайте приложение "Счетчик кликов". Приложение должно содержать кнопку и метку, отображающую количество нажатий на кнопку. При каждом нажатии на кнопку значение счетчика должно увеличиваться на 1. 

import tkinter as tk

clicks = 0

def add_click():
    global clicks
    clicks = clicks + 1
    counter_label.config(text="Нажатий: " + str(clicks))

window = tk.Tk()
window.title("Счётчик кликов")

frame = tk.Frame(window)
frame.pack(padx=20, pady=20)

counter_label = tk.Label(frame, text="Нажатий: 0")
counter_label.pack(pady=5)

click_button = tk.Button(frame, text="Кликни", command=add_click)
click_button.pack(pady=5)

window.mainloop()


# Создайте приложение "Конвертер температур". Приложение должно позволять пользователю вводить значение температуры в градусах Цельсия и конвертировать его в градусы Фаренгейта. Результат конвертации должен отображаться на экране.

import tkinter as tk

def convert():
    try:
        celsius = float(entry.get())
        fahrenheit = celsius * 9 / 5 + 32
        result_label.config(text="Фаренгейт: " + str(round(fahrenheit, 1)))
    except ValueError:
        result_label.config(text="Введите число, например 25")

window = tk.Tk()
window.title("Конвертер температур")

frame = tk.Frame(window)
frame.pack(padx=20, pady=20)

hint_label = tk.Label(frame, text="Температура в градусах Цельсия:")
hint_label.pack(pady=5)

entry = tk.Entry(frame)
entry.pack(pady=5)

convert_button = tk.Button(frame, text="Конвертировать", command=convert)
convert_button.pack(pady=5)

result_label = tk.Label(frame, text="Результат появится здесь")
result_label.pack(pady=5)

window.mainloop()