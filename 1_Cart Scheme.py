class Product:
    def __init__ (self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_product(self):
        print(f"{self.name} has a price of {self.price}  and we have {self.quantity} available!" )


class Cart:
    def __init__(self):
        self.items = []

    def add_products(self, product):
        self.items.append(product)
        print(f"Added {product.name} to the cart.")

    def remove_product(self, product_name):
        for product in self.items:
            if product.name.lower() == product_name.lower():
                self.items.remove(product)
                print(f"Removed {product.name} from the cart.")
                return
        print(f"No product named '{product_name}' found in the cart.")

    def calculate_total(self):
        total = 0
        for product in self.items:
            total += product.price * product.quantity
        return total
        
    def display_cart(self):
        if not self.items:
            print("Your cart is empty")
        else:
            print("Cart contents: ")
            for product in self.items:
                print(f"-{product.name}: {product.price} x {product.quantity}")
            print(f"Total: {self.calculate_total()}")

p1 = Product("Laptop", 80000, 1)
p2 = Product("Mouse", 1500, 2)

my_cart = Cart()

my_cart.add_products(p1)
my_cart.add_products(p2)

my_cart.display_cart()
print("Total:", my_cart.calculate_total())

my_cart.remove_product("Mouse")

my_cart.display_cart()