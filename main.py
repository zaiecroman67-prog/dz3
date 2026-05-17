class Product:
    def __init__(self, name, price, in_stock=True):
        self.name = name
        self.price = price
        self.in_stock = in_stock

    def __str__(self):
        return f"{self.name} - {self.price}"


class Cart:
    def __init__(self):
        self.items = []

    def add_product(self, product):
        if product.in_stock:
            self.items.append(product)
            print(f"Додано: {product.name}")
        else:
            print(f"Товар '{product.name}' відсутній")

    def remove_product(self, product_name):
        for product in self.items:
            if product.name == product_name:
                self.items.remove(product)
                print(f"Видалено: {product_name}")
                return
        print("Товар не знайдено в кошику")

    def total_price(self):
        total = sum(product.price for product in self.items)
        return total

    def show_cart(self):
        if not self.items:
            print("Кошик порожній")
        else:
            for product in self.items:
                print(product)
            print(f"Загальна сума: {self.total_price()}")