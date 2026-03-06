from class_product import Product
from products import Products

products_store = Products()
products_store.add_product(Product("sigma", 111, 11, 1111111))
products_store.print_all_product()
products_store.remove_product_by_cod(111)
products_store.remove_product_by_cod(111)
products_store.print_all_product()