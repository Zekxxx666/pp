import tkinter as tk

def fist_knowledge():
    window = tk.Tk()
    greeting = tk.Label(text="Привет, Tkinter!") #Созданное ранее окно не меняется.
    #Создается виджет ярлыка, однако пока не добавляется на окно.
    #  Есть несколько способов добавления виджетов на окно. 
    # Сейчас можно использовать метод .pack() от виджета ярлыка:
    greeting.pack()
    window.mainloop() #window.mainloop() указывает Python, что нужно запустить цикл событий Tkinter.

def first_program():
    window = tk.Tk()
    widget = tk.Label(text="Python рулит")
    widget.pack()

    window.mainloop()

def wiget_Lable():
    #Может показаться странным,
    #что ярлык в окне не является квадратным,
    #хотя параметр как ширины, 
    #так и высоты равен 20.
    #Все оттого, что ширина и высота измеряются в текстовых юнитах.
    window = tk.Tk()
    label = tk.Label(text="Hello, Tkinter")
    #так же у виджета Lable можно изменять цвет текста и заднего плана:

    label = tk.Label(
        text="Hello, Tkinter",
        foreground="white", #изменение цвета текста
        background="black" #изменение цвета заднего плана
    )
    #некоторые цвета которые можно использовать:
    #red — красный
    #red — красный
    #orange — оранжевый
    #yellow — желтый
    #green — зеленый
    #blue — синий
    #purple — сиреневый

    #так же можно использовать шестнадцатеричные значения RGB:

    label = tk.Label(text="Привет, Tkinter!", background="#FFFFFFFF")
    
    #вместо использования больших слов: background и frontgraund можно использовать bg и fg

    label = tk.Label(
        text="Hello, Tkinter",
        fg="white", #изменение цвета текста
        bg="black" #изменение цвета заднего плана
    )

    #так же можно управлять длиной и высотой ярлыка:

    label = tk.Label(
        text="Hello, Tkinter",
        fg="white",
        bg="black",
        width=20, #длина 
        height=20 #высота
    )

    label.pack()
    window.mainloop()

def widget_Button():#Виджеты Button нужны для создания кликабельных кнопок.
    window = tk.Tk()
    button = tk.Button(
        text="Нажми на меня!",
        width=25,
        height=5,
        bg="black",
        fg="red"
    )
    button.pack()
    window.mainloop()

def widget_Entry():#Однострочное текстовое поле
    window = tk.Tk()
    entry = tk.Entry(bg="black", fg="yellow", width=50)
    #для entry интересен не процесс создания стиля, а то, как получить эти входные данные от пользователя.
    #команды для entry:
    #Получение всего текста через .get()
    #Удаление текста через .delete()
    #Вставка нового текста через .insert()   
    entry.pack()
    name = entry.get()
    print(name)
    window.mainloop()
    
    
wiget_Lable()
