menu.py
class MenuItem:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

class Menu:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def display_menu(self):
        for i, item in enumerate(self.items, 1):
            print(f"{i}. {item.name} - ${item.price} ({item.quantity} available)")

cart.py
class Cart:
    def __init__(self):
        self.items = {}

    def add_item(self, item, quantity):
        if item.name in self.items:
            self.items[item.name]['quantity'] += quantity
        else:
            self.items[item.name] = {'item': item, 'quantity': quantity}

    def remove_item(self, item_name):
        if item_name in self.items:
            del self.items[item_name]

    def display_cart(self):
        for item in self.items.values():
            print(f"{item['item'].name} - ${item['item'].price} x {item['quantity']}")

order.py
class Order:
    def __init__(self, cart):
        self.cart = cart

    def calculate_total(self):
        total = 0
        for item in self.cart.items.values():
            total += item['item'].price * item['quantity']
        return total

main.py
from menu import Menu
from cart import Cart
from order import Order

def main():
    menu = Menu()
    menu.add_item(MenuItem("Burger", 10.99, 10))
    menu.add_item(MenuItem("Fries", 2.99, 20))
    menu.add_item(MenuItem("Soda", 1.99, 30))

    cart = Cart()

    while True:
        print("\nMenu:")
        menu.display_menu()
        print("\nCart:")
        cart.display_cart()
        print("\nOptions:")
        print("1. Add item to cart")
        print("2. Remove item from cart")
        print("3. Calculate total bill")
        print("4. Checkout")
        print("5. Restart")

        choice = input("Enter your choice: ")

        if choice == "1":
            item_number = int(input("Enter the item number: ")) - 1
            quantity = int(input("Enter the quantity: "))
            cart.add_item(menu.items[item_number], quantity)
        elif choice == "2":
            item_name = input("Enter the item name: ")
            cart.remove_item(item_name)
        elif choice == "3":
            total = Order(cart).calculate_total()
            print(f"Total bill: ${total:.2f}")
        elif choice == "4":
            total = Order(cart).calculate_total()
            print(f"Total bill: ${total:.2f}")
            print("Thank you for ordering!")
            break
        elif choice == "5":
            cart = Cart()
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()