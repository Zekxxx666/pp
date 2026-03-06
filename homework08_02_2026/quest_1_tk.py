import tkinter as tk

def button_click():
    print("Button clicked!")

root = tk.Tk()
root.title("игровые компьютеры")
root.geometry("1600x900")
label = tk.Label(root, text="Добро пожаловать в приложение!")
label.pack(pady=20)
root.title("Button Example")
button = tk.Button(root, text="Click Me", command=button_click)
button.pack()
root.mainloop()