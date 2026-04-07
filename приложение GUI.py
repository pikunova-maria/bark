from tkinter import *
from tkinter import ttk, messagebox
def format_russian_plural(value, words):
    n = value % 100
    if 11 <= n <= 14:
        return words[2]
    n = n % 10
    if n == 1:
        return words[0]
    elif 2 <= n <= 4:
        return words[1]
    else:
        return words[2]
def calculate_time():
    try:
        h1 = int(entry_h1.get())
        m1 = int(entry_m1.get())
        h2 = int(entry_h2.get())
        m2 = int(entry_m2.get())
        operation = operation_var.get()
        if not (0 <= m1 < 60) or not (0 <= m2 < 60):
            messagebox.showerror("Ошибка", "Минуты должны быть от 0 до 59!")
            return
        if operation == '+':
            total_minutes = (h1 + h2) * 60 + m1 + m2
        elif operation == '-':
            total_minutes = (h1 * 60 + m1) - (h2 * 60 + m2)
            if total_minutes < 0:
                messagebox.showwarning("Внимание", "Результат отрицательный! Показываю модуль.")
                total_minutes = abs(total_minutes)
        else:
            messagebox.showerror("Ошибка", "Выберите операцию!")
            return
        hours = total_minutes // 60
        minutes = total_minutes % 60
        h_word = format_russian_plural(hours, ("час", "часа", "часов"))
        m_word = format_russian_plural(minutes, ("минута", "минуты", "минут"))
        result_label.config(text=f"Результат: {hours} {h_word} {minutes} {m_word}")
    except ValueError:
        messagebox.showerror("Ошибка", "Пожалуйста, введите корректные числа!")


def clear_all():
    entry_h1.delete(0, END)
    entry_m1.delete(0, END)
    entry_h2.delete(0, END)
    entry_m2.delete(0, END)
    operation_var.set('')
    result_label.config(text="Результат:")
    entry_h1.focus()


root = Tk()
root.title("Калькулятор временных промежутков:)")
root.geometry("420x520+600+100")
root.resizable(False, False)
root.configure(bg="#f0f0f0")
root.iconbitmap(default="clock_diff.ico")

title_label = Label(root, text="Калькулятор временных промежутков",
                    font=("Arial", 16, "bold"), bg="#f0f0f0", fg="#2c3e50")
title_label.pack(pady=15)

frame1 = LabelFrame(root, text="Первый промежуток", font=("Arial", 10, "bold"),
                    bg="#f0f0f0", fg="#34495e", padx=10, pady=10)
frame1.pack(pady=5, padx=20, fill="x")

inner1 = Frame(frame1, bg="#f0f0f0")
inner1.pack()

Label(inner1, text="Часы:", bg="#f0f0f0").grid(row=0, column=0, padx=5, sticky="e")
entry_h1 = Entry(inner1, width=8, font=("Arial", 11), justify="center")
entry_h1.grid(row=0, column=1, padx=5, pady=2)
entry_h1.insert(0, "0")

Label(inner1, text="Минуты:", bg="#f0f0f0").grid(row=0, column=2, padx=5, sticky="e")
entry_m1 = Entry(inner1, width=8, font=("Arial", 11), justify="center")
entry_m1.grid(row=0, column=3, padx=5, pady=2)
entry_m1.insert(0, "0")

operation_frame = Frame(root, bg="#f0f0f0")
operation_frame.pack(pady=10)

Label(operation_frame, text="Операция:", font=("Arial", 10, "bold"),
      bg="#f0f0f0").pack(side="left", padx=10)

operation_var = StringVar()
radio_plus = Radiobutton(operation_frame, text="Сложить (+)", variable=operation_var,
                         value='+', font=("Arial", 10), bg="#f0f0f0", activebackground="#f0f0f0")
radio_plus.pack(side="left", padx=10)

radio_minus = Radiobutton(operation_frame, text="Вычесть (-)", variable=operation_var,
                          value='-', font=("Arial", 10), bg="#f0f0f0", activebackground="#f0f0f0")
radio_minus.pack(side="left", padx=10)

frame2 = LabelFrame(root, text="Второй промежуток", font=("Arial", 10, "bold"),
                    bg="#f0f0f0", fg="#34495e", padx=10, pady=10)
frame2.pack(pady=5, padx=20, fill="x")

inner2 = Frame(frame2, bg="#f0f0f0")
inner2.pack()

Label(inner2, text="Часы:", bg="#f0f0f0").grid(row=0, column=0, padx=5, sticky="e")
entry_h2 = Entry(inner2, width=8, font=("Arial", 11), justify="center")
entry_h2.grid(row=0, column=1, padx=5, pady=2)
entry_h2.insert(0, "0")

Label(inner2, text="Минуты:", bg="#f0f0f0").grid(row=0, column=2, padx=5, sticky="e")
entry_m2 = Entry(inner2, width=8, font=("Arial", 11), justify="center")
entry_m2.grid(row=0, column=3, padx=5, pady=2)
entry_m2.insert(0, "0")

btn_frame = Frame(root, bg="#f0f0f0")
btn_frame.pack(pady=20)

btn_calc = ttk.Button(btn_frame, text="Рассчитать", command=calculate_time, style="Accent.TButton")
btn_calc.pack(side="left", padx=10, ipadx=20, ipady=5)

btn_clear = ttk.Button(btn_frame, text="Очистить", command=clear_all)
btn_clear.pack(side="left", padx=10, ipadx=20, ipady=5)

result_frame = Frame(root, bg="#e8f4f8", relief="sunken", bd=2)
result_frame.pack(pady=10, padx=20, fill="x")

result_label = Label(result_frame, text="Результат:", font=("Arial", 12, "bold"),
                     bg="#e8f4f8", fg="#2c3e50", pady=15)
result_label.pack()
footer = Label(root, text="Вводите часы и минуты для каждого промежутка",
               font=("Arial", 8), bg="#f0f0f0", fg="#7f8c8d")
footer.pack(side="bottom", pady=10)
entry_h1.bind('<Return>', lambda e: entry_m1.focus())
entry_m1.bind('<Return>', lambda e: entry_h2.focus())
entry_h2.bind('<Return>', lambda e: entry_m2.focus())
entry_m2.bind('<Return>', lambda e: calculate_time())
entry_h1.focus()
root.mainloop()