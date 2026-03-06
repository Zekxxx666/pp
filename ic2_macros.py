# reactor_macro_sim.py
import tkinter as tk
from tkinter import ttk, messagebox

class ReactorSimulator:
    def __init__(self, master):
        self.master = master
        master.title("IC2 Reactor Macro (Локальная симуляция)")
        self.grid_size = 9  # базовая сетка камеры (пример)
        self.cameras = 1
        self.inventory = {
            "HeatExchanger": 64,
            "ReactorComponent": 32,
            "OtherPart": 16
        }

        self.create_widgets()
        self.update_reactor_grid()

    def create_widgets(self):
        left = tk.Frame(self.master)
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        right = tk.Frame(self.master)
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Инвентарь пользователя (модель)
        lbl_inv = tk.Label(left, text="Инвентарь (симуляция)")
        lbl_inv.pack(anchor="w")

        self.inv_list = tk.Listbox(left, height=10)
        for name, qty in self.inventory.items():
            self.inv_list.insert(tk.END, f"{name} x{qty}")
        self.inv_list.pack(fill=tk.BOTH, expand=True)

        # Выбор элементов для размещения
        self.part_var = tk.StringVar(value="HeatExchanger")
        parts_frame = tk.LabelFrame(left, text="Выберите компонент для размещения")
        parts_frame.pack(fill=tk.X, pady=5)

        for part in ["HeatExchanger", "ReactorComponent", "OtherPart"]:
            rb = tk.Radiobutton(parts_frame, text=part, value=part, variable=self.part_var)
            rb.pack(anchor="w")

        qty_frame = tk.Frame(left)
        qty_frame.pack(fill=tk.X, pady=5)
        tk.Label(qty_frame, text="Количество:").pack(side=tk.LEFT)
        self.qty_entry = tk.Entry(qty_frame, width=5)
        self.qty_entry.insert(0, "1")
        self.qty_entry.pack(side=tk.LEFT)

        btn_place = tk.Button(left, text="Разместить в реакторе", command=self.place_in_reactor)
        btn_place.pack(pady=5)

        # Настройка количества камер
        cam_frame = tk.LabelFrame(right, text="Настройка камер реактора")
        cam_frame.pack(fill=tk.X, pady=5)

        self.cam_var = tk.IntVar(value=1)
        cam_slider = tk.Scale(cam_frame, from_=1, to=self.grid_size, orient=tk.HORIZONTAL,
                              label="Количество камер", variable=self.cam_var, command=self.on_cam_change)
        cam_slider.pack(fill=tk.X)

        # Таблица реактора (визуализация)
        reactor_frame = tk.LabelFrame(right, text="Реактор (построение)")
        reactor_frame.pack(fill=tk.BOTH, expand=True)

        self.reactor_canvas = tk.Canvas(reactor_frame, width=320, height=320, bg="black")
        self.reactor_canvas.pack(fill=tk.BOTH, expand=True)
        self.cell_size = 32
        self.cells = []

        # Контрольная кнопка очистки
        btn_clear = tk.Button(right, text="Очистить reactor", command=self.clear_reactor)
        btn_clear.pack(pady=5)

    def on_cam_change(self, value):
        self.cameras = int(value)
        self.update_reactor_grid()

    def place_in_reactor(self):
        part = self.part_var.get()
        try:
            qty = int(self.qty_entry.get())
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректное число для количества.")
            return

        if qty <= 0:
            messagebox.showerror("Ошибка", "Количество должно быть положительным.")
            return

        # Симулятивная логика: разместить в реакторе приоритетно в первые свободные клетки
        placed = 0
        for r in range(self.grid_size):
            for c in range(self.grid_size):
                if placed >= qty:
                    break
                if not self.is_cell_occupied(r, c):
                    self.place_block(r, c, part)
                    placed += 1
            if placed >= qty:
                break

        if placed > 0:
            self.consume_from_inventory(part, placed)
            self.refresh_inv()
            self.update_reactor_grid()
        else:
            messagebox.showinfo("Инфо", "Нет доступных мест в реакторе.")

    def grid_coords(self, r, c):
        x = c * self.cell_size + 4
        y = r * self.cell_size + 4
        return x, y

    def is_cell_occupied(self, r, c):
        for cell in self.cells:
            if cell["r"] == r and cell["c"] == c:
                return True
        return False

    def place_block(self, r, c, part):
        x, y = self.grid_coords(r, c)
        color = {"HeatExchanger": "lightblue",
                 "ReactorComponent": "orange",
                 "OtherPart": "green"}.get(part, "gray")
        size = self.cell_size - 6
        rect = self.reactor_canvas.create_rectangle(x, y, x + size, y + size, fill=color, outline="white")
        self.cells.append({"r": r, "c": c, "id": rect, "part": part})

    def consume_from_inventory(self, part, count):
        if part in self.inventory:
            self.inventory[part] = max(0, self.inventory[part] - count)

    def refresh_inv(self):
        self.inv_list.delete(0, tk.END)
        for name, qty in self.inventory.items():
            self.inv_list.insert(tk.END, f"{name} x{qty}")

    def clear_reactor(self):
        for cell in self.cells:
            self.reactor_canvas.delete(cell["id"])
        self.cells.clear()
        self.update_reactor_grid()

    def update_reactor_grid(self):
        # Просто перерисовываем сетку в соответствии с текущим размером камер
        # В этой упрощенной версии мы позволяем визуально увидеть размещение в 9x9 сетке
        # Реальные ограничения по камерам не реализованы детально.
        # Это место можно расширить под реальные правила расстановки.
        pass

    def run(self):
        self.master.mainloop()

def main():
    root = tk.Tk()
    app = ReactorSimulator(root)
    app.run()

if __name__ == "__main__":
    main()