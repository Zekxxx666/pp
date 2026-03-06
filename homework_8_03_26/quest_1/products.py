from class_product import Product

class Products:
    def __init__(self):
        self._products = []

    def get_info(self, name_product: str) -> None:
        found = False
        for item in self._products:
            if item._name.lower() == name_product.lower():
                print(item)
                found = True
        if not found:
            print(f"Продукта с именем {name_product} не найдено")

    def update_quantity(self, name_product: str, new_quantity: int) -> None:
        found = False
        for item in self._products:
            if item._name.lower() == name_product.lower():
                item._quantity_in_stock = new_quantity
                found = True
        if not found:
            print(f"Продукта с названием {name_product} не найдено")

    def update_price(self, name_product: str, new_price: int) -> None:
        found = False
        for item in self._products:
            if item._name.lower() == name_product.lower():
                item._price_per_unit = new_price
                found = True
        if not found:
            print(f"Продукта с названием {name_product} не найдено")

    def print_all_product(self) -> None:
        if not self._products:
            print("Продуктов нет")
        else:
            for item in self._products:
                print(item)

    def remove_product_by_cod(self, cod_product: int) -> None:
        for i, item in enumerate(self._products):
            if item._cod_product == cod_product:
                del self._products[i]
                print(f"Продукт с кодом {cod_product} удален")
                return
        print(f"Продукта с кодом {cod_product} не найдено")

    def add_product(self, product: Product) -> None:
        self._products.append(product)