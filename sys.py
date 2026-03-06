import tkinter as tk
from tkinter import ttk, messagebox
from dataclasses import dataclass
from typing import List, Optional
import json

# ==================== ДАТА-КЛАСС ДЛЯ КОМПЬЮТЕРА ====================
@dataclass
class GamingPC:
    id: int
    name: str
    processor: str
    gpu: str
    ram: int  # ГБ
    storage: int  # ГБ
    price: float
    on_sale: bool = False
    
    def price_with_discount(self):
        """Возвращает цену со скидкой 10%, если компьютер на распродаже"""
        if self.on_sale:
            return self.price * 0.9
        return self.price
    
    def increase_ram(self, additional_gb: int):
        """Увеличивает объем ОЗУ"""
        self.ram += additional_gb
    
    def mark_on_sale(self):
        """Помечает компьютер как распродажа"""
        self.on_sale = True

# ==================== ГЛАВНОЕ ПРИЛОЖЕНИЕ ====================
class GamingPCApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Управление игровыми компьютерами")
        self.root.geometry("1000x700")
        self.root.configure(bg="#f0f0f0")
        
        # Хранилище компьютеров
        self.computers: List[GamingPC] = []
        self.next_id = 1
        
        # Создание GUI
        self.setup_ui()
        self.load_sample_data()
    
    def setup_ui(self):
        # Стили
        style = ttk.Style()
        style.theme_use("clam")
        
        # Основные фреймы
        left_frame = tk.Frame(self.root, bg="#e8e8e8", width=300)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        
        right_frame = tk.Frame(self.root, bg="#f0f0f0")
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # ============ ЛЕВАЯ ПАНЕЛЬ: ФОРМА ДОБАВЛЕНИЯ/РЕДАКТИРОВАНИЯ ============
        form_frame = tk.LabelFrame(left_frame, text="Данные компьютера", 
                                   bg="#e8e8e8", font=("Arial", 12, "bold"), pady=10)
        form_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Поля ввода
        fields = [
            ("Название:", "name"),
            ("Процессор:", "processor"),
            ("Видеокарта:", "gpu"),
            ("ОЗУ (ГБ):", "ram"),
            ("Хранилище (ГБ):", "storage"),
            ("Цена (руб):", "price")
        ]
        
        self.entries = {}
        for i, (label_text, field_name) in enumerate(fields):
            label = tk.Label(form_frame, text=label_text, bg="#e8e8e8", anchor="w")
            label.grid(row=i, column=0, sticky="w", padx=5, pady=5)
            
            entry = tk.Entry(form_frame, width=25)
            entry.grid(row=i, column=1, padx=5, pady=5, sticky="ew")
            self.entries[field_name] = entry
        
        # Кнопки действий с формой
        button_frame = tk.Frame(form_frame, bg="#e8e8e8")
        button_frame.grid(row=len(fields), column=0, columnspan=2, pady=10)
        
        tk.Button(button_frame, text="Добавить", command=self.add_computer,
                  bg="#FF00FF", fg="white", width=12).pack(side=tk.LEFT, padx=2)
        tk.Button(button_frame, text="Сохранить", command=self.update_computer,
                  bg="#2196F3", fg="white", width=12).pack(side=tk.LEFT, padx=2)
        tk.Button(button_frame, text="Очистить", command=self.clear_form,
                  bg="#FF9800", fg="white", width=12).pack(side=tk.LEFT, padx=2)
        
        # ============ ЛЕВАЯ ПАНЕЛЬ: БЫСТРЫЕ ДЕЙСТВИЯ ============
        actions_frame = tk.LabelFrame(left_frame, text="Быстрые действия", 
                                      bg="#e8e8e8", font=("Arial", 12, "bold"), pady=10)
        actions_frame.pack(fill=tk.X, padx=5, pady=10)
        
        # Увеличение ОЗУ
        ram_frame = tk.Frame(actions_frame, bg="#e8e8e8")
        ram_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(ram_frame, text="Увеличить ОЗУ на:", bg="#e8e8e8").pack(side=tk.LEFT)
        self.ram_increment = tk.Spinbox(ram_frame, from_=1, to=64, width=8)
        self.ram_increment.pack(side=tk.LEFT, padx=5)
        tk.Button(ram_frame, text="Применить", command=self.increase_ram_by_id,
                  bg="#9C27B0", fg="white").pack(side=tk.LEFT)
        
        # Фильтр по видеокарте
        gpu_frame = tk.Frame(actions_frame, bg="#e8e8e8")
        gpu_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(gpu_frame, text="Минимальная видеокарта:", bg="#e8e8e8").pack(side=tk.LEFT)
        self.gpu_filter_var = tk.StringVar()
        gpu_combo = ttk.Combobox(gpu_frame, textvariable=self.gpu_filter_var, 
                                 values=["RTX 3050", "RTX 3060", "RTX 3070", 
                                         "RTX 3080", "RTX 3090", "RTX 4060",
                                         "RTX 4070", "RTX 4080", "RTX 4090"],
                                 width=15)
        gpu_combo.pack(side=tk.LEFT, padx=5)
        gpu_combo.set("RTX 3060")
        
        # ============ ПРАВАЯ ПАНЕЛЬ: ТАБЛИЦА КОМПЬЮТЕРОВ ============
        # Панель инструментов таблицы
        table_toolbar = tk.Frame(right_frame, bg="#f0f0f0")
        table_toolbar.pack(fill=tk.X, pady=(0, 5))
        
        tk.Label(table_toolbar, text="Поиск:", bg="#f0f0f0").pack(side=tk.LEFT, padx=(0, 5))
        self.search_var = tk.StringVar()
        self.search_var.trace("w", self.filter_table)
        search_entry = tk.Entry(table_toolbar, textvariable=self.search_var, width=30)
        search_entry.pack(side=tk.LEFT, padx=5)
        
        # Кнопки специальных действий
        tk.Button(table_toolbar, text="Самые дорогие/дешевые", 
                  command=self.show_extreme_prices, bg="#009688", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(table_toolbar, text="Фильтр по видеокарте", 
                  command=self.filter_by_gpu, bg="#673AB7", fg="white").pack(side=tk.LEFT, padx=5)
        
        # Создание таблицы
        columns = ("ID", "Название", "Процессор", "Видеокарта", "ОЗУ", "Хранилище", "Цена", "Распродажа", "Цена со скидкой")
        self.tree = ttk.Treeview(right_frame, columns=columns, show="headings", height=20)
        
        # Настройка колонок
        col_widths = [50, 150, 120, 100, 60, 80, 100, 80, 120]
        for col, width in zip(columns, col_widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=width, anchor="center")
        
        # Добавление скроллбара
        scrollbar = ttk.Scrollbar(right_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Бинд двойного клика для редактирования
        self.tree.bind("<Double-1>", self.on_tree_double_click)
        
        # Панель статуса
        self.status_bar = tk.Label(right_frame, text="Готово", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def load_sample_data(self):
        """Загрузка тестовых данных"""
        sample_data = [
            GamingPC(1, "CyberPower Extreme", "Intel i9-13900K", "RTX 4090", 32, 2000, 250000),
            GamingPC(2, "Aurora R15", "AMD Ryzen 9 7950X", "RTX 4080", 64, 4000, 200000),
            GamingPC(3, "Predator Orion", "Intel i7-13700K", "RTX 4070 Ti", 32, 2000, 150000),
            GamingPC(4, "ROG Strix", "AMD Ryzen 7 7800X3D", "RTX 4060 Ti", 16, 1000, 120000),
            GamingPC(5, "Legion Tower", "Intel i5-13600K", "RTX 4060", 16, 1000, 90000),
        ]
        self.computers = sample_data
        self.next_id = 6
        self.update_table()
    
    def update_table(self, computers: Optional[List[GamingPC]] = None):
        """Обновление таблицы"""
        # Очистка таблицы
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Заполнение данными
        data_source = computers if computers is not None else self.computers
        for pc in data_source:
            sale_text = "✅ Да" if pc.on_sale else "❌ Нет"
            discounted_price = pc.price_with_discount()
            price_color = "red" if pc.on_sale else "black"
            
            self.tree.insert("", tk.END, values=(
                pc.id,
                pc.name,
                pc.processor,
                pc.gpu,
                f"{pc.ram} ГБ",
                f"{pc.storage} ГБ",
                f"{pc.price:,.0f} руб",
                sale_text,
                f"{discounted_price:,.0f} руб"
            ))
        
        self.status_bar.config(text=f"Показано компьютеров: {len(data_source)}")
    
    def add_computer(self):
        """Добавление нового компьютера"""
        try:
            # Валидация данных
            name = self.entries["name"].get().strip()
            processor = self.entries["processor"].get().strip()
            gpu = self.entries["gpu"].get().strip()
            ram = int(self.entries["ram"].get())
            storage = int(self.entries["storage"].get())
            price = float(self.entries["price"].get())
            
            if not all([name, processor, gpu]):
                messagebox.showerror("Ошибка", "Все текстовые поля должны быть заполнены")
                return
            
            # Создание нового компьютера
            new_pc = GamingPC(
                id=self.next_id,
                name=name,
                processor=processor,
                gpu=gpu,
                ram=ram,
                storage=storage,
                price=price
            )
            
            self.computers.append(new_pc)
            self.next_id += 1
            self.update_table()
            self.clear_form()
            messagebox.showinfo("Успех", "Компьютер успешно добавлен!")
            
        except ValueError:
            messagebox.showerror("Ошибка", "Проверьте корректность числовых полей (ОЗУ, Хранилище, Цена)")
    
    def on_tree_double_click(self, event):
        """Заполнение формы при двойном клике на строке таблицы"""
        selection = self.tree.selection()
        if not selection:
            return
        
        item = self.tree.item(selection[0])
        pc_id = item["values"][0]
        
        # Поиск компьютера по ID
        pc = self.find_computer_by_id(pc_id)
        if pc:
            self.clear_form()
            self.entries["name"].insert(0, pc.name)
            self.entries["processor"].insert(0, pc.processor)
            self.entries["gpu"].insert(0, pc.gpu)
            self.entries["ram"].insert(0, str(pc.ram))
            self.entries["storage"].insert(0, str(pc.storage))
            self.entries["price"].insert(0, str(pc.price))
            self.current_pc_id = pc.id
    
    def find_computer_by_id(self, pc_id: int) -> Optional[GamingPC]:
        """Поиск компьютера по ID"""
        for pc in self.computers:
            if pc.id == pc_id:
                return pc
        return None
    
    def find_computer_index_by_id(self, pc_id: int) -> Optional[int]:
        """Поиск индекса компьютера по ID"""
        for i, pc in enumerate(self.computers):
            if pc.id == pc_id:
                return i
        return None
    
    def update_computer(self):
        """Обновление выбранного компьютера"""
        if not hasattr(self, 'current_pc_id'):
            messagebox.showwarning("Внимание", "Сначала выберите компьютер для редактирования")
            return
        
        try:
            idx = self.find_computer_index_by_id(self.current_pc_id)
            if idx is None:
                messagebox.showerror("Ошибка", "Компьютер не найден")
                return
            
            # Обновление данных
            pc = self.computers[idx]
            pc.name = self.entries["name"].get().strip()
            pc.processor = self.entries["processor"].get().strip()
            pc.gpu = self.entries["gpu"].get().strip()
            pc.ram = int(self.entries["ram"].get())
            pc.storage = int(self.entries["storage"].get())
            pc.price = float(self.entries["price"].get())
            
            self.update_table()
            self.clear_form()
            messagebox.showinfo("Успех", "Данные обновлены!")
            
        except ValueError:
            messagebox.showerror("Ошибка", "Проверьте корректность данных")
    
    def clear_form(self):
        """Очистка формы ввода"""
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        if hasattr(self, 'current_pc_id'):
            delattr(self, 'current_pc_id')
    
    def increase_ram_by_id(self):
        """Увеличение ОЗУ по ID"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Внимание", "Выберите компьютер в таблице")
            return
        
        item = self.tree.item(selection[0])
        pc_id = item["values"][0]
        
        try:
            increment = int(self.ram_increment.get())
            pc = self.find_computer_by_id(pc_id)
            if pc:
                pc.increase_ram(increment)
                self.update_table()
                messagebox.showinfo("Успех", f"ОЗУ увеличено на {increment} ГБ")
            else:
                messagebox.showerror("Ошибка", "Компьютер не найден")
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректное число для увеличения ОЗУ")
    
    def show_extreme_prices(self):
        """Показать самый дорогой и самый дешевый компьютеры"""
        if not self.computers:
            messagebox.showinfo("Информация", "Список компьютеров пуст")
            return
        
        # Поиск самого дорогого и дешевого по цене со скидкой
        most_expensive = max(self.computers, key=lambda pc: pc.price_with_discount())
        cheapest = min(self.computers, key=lambda pc: pc.price_with_discount())
        
        # Создание отдельного окна для отображения
        result_window = tk.Toplevel(self.root)
        result_window.title("Самые дорогие и дешевые компьютеры")
        result_window.geometry("500x300")
        
        tk.Label(result_window, text="Самый дорогой компьютер:", 
                 font=("Arial", 12, "bold")).pack(pady=(20, 10))
        
        info_frame1 = tk.Frame(result_window)
        info_frame1.pack(pady=5)
        
        labels1 = [
            f"Название: {most_expensive.name}",
            f"Процессор: {most_expensive.processor}",
            f"Видеокарта: {most_expensive.gpu}",
            f"ОЗУ: {most_expensive.ram} ГБ",
            f"Цена: {most_expensive.price:,.0f} руб",
            f"Цена со скидкой: {most_expensive.price_with_discount():,.0f} руб"
        ]
        
        for text in labels1:
            tk.Label(info_frame1, text=text, anchor="w").pack(fill=tk.X)
        
        tk.Label(result_window, text="Самый дешевый компьютер:", 
                 font=("Arial", 12, "bold")).pack(pady=(20, 10))
        
        info_frame2 = tk.Frame(result_window)
        info_frame2.pack(pady=5)
        
        labels2 = [
            f"Название: {cheapest.name}",
            f"Процессор: {cheapest.processor}",
            f"Видеокарта: {cheapest.gpu}",
            f"ОЗУ: {cheapest.ram} ГБ",
            f"Цена: {cheapest.price:,.0f} руб",
            f"Цена со скидкой: {cheapest.price_with_discount():,.0f} руб"
        ]
        
        for text in labels2:
            tk.Label(info_frame2, text=text, anchor="w").pack(fill=tk.X)
    
    def filter_by_gpu(self):
        """Фильтрация компьютеров по видеокарте"""
        gpu_filter = self.gpu_filter_var.get()
        if not gpu_filter:
            messagebox.showwarning("Внимание", "Выберите видеокарту для фильтрации")
            return
        
        # Карта "силы" видеокарт (для упрощенного сравнения)
        gpu_hierarchy = {
            "RTX 3050": 1, "RTX 3060": 2, "RTX 3070": 3,
            "RTX 3080": 4, "RTX 3090": 5, "RTX 4060": 6,
            "RTX 4070": 7, "RTX 4080": 8, "RTX 4090": 9
        }
        
        min_strength = gpu_hierarchy.get(gpu_filter, 0)
        
        filtered_pcs = []
        for pc in self.computers:
            # Извлекаем номер из названия видеокарты
            gpu_name = pc.gpu.upper()
            pc_strength = 0
            
            for gpu_model, strength in gpu_hierarchy.items():
                if gpu_model in gpu_name:
                    pc_strength = strength
                    break
            
            if pc_strength >= min_strength:
                filtered_pcs.append(pc)
        
        if filtered_pcs:
            self.update_table(filtered_pcs)
            self.status_bar.config(text=f"Найдено {len(filtered_pcs)} компьютеров с видеокартой {gpu_filter} или лучше")
        else:
            messagebox.showinfo("Результат", f"Компьютеры с видеокартой {gpu_filter} или лучше не найдены")
            self.update_table()
    
    def filter_table(self, *args):
        """Фильтрация таблицы по поисковому запросу"""
        query = self.search_var.get().lower()
        
        if not query:
            self.update_table()
            return
        
        filtered = []
        for pc in self.computers:
            # Поиск по всем текстовым полям
            search_fields = [
                pc.name.lower(),
                pc.processor.lower(),
                pc.gpu.lower(),
                str(pc.id)
            ]
            
            if any(query in field for field in search_fields):
                filtered.append(pc)
        
        self.update_table(filtered)

# ==================== ЗАПУСК ПРИЛОЖЕНИЯ ====================
if __name__ == "__main__":
    root = tk.Tk()
    app = GamingPCApp(root)
    root.mainloop()