class Product:
    def __init__(self, name: str, cod_product: int, quantity_in_stock: int, price_per_unit: int) -> None:
        self._name = name
        self._cod_product = cod_product
        self._quantity_in_stock = quantity_in_stock
        self._price_per_unit = price_per_unit

  