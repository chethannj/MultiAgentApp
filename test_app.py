# test_menu.py
import unittest
from menu import Menu, MenuItem

class TestMenu(unittest.TestCase):
    def test_add_item(self):
        menu = Menu()
        item = MenuItem("Burger", 10.99, 10)
        menu.add_item(item)
        self.assertEqual(len(menu.items), 1)

    def test_display_menu(self):
        menu = Menu()
        item1 = MenuItem("Burger", 10.99, 10)
        item2 = MenuItem("Fries", 2.99, 20)
        menu.add_item(item1)
        menu.add_item(item2)
        output = menu.display_menu()
        self.assertIn("1. Burger - $10.99 (10 available)", output)
        self.assertIn("2. Fries - $2.99 (20 available)", output)

# test_cart.py
import unittest
from cart import Cart

class TestCart(unittest.TestCase):
    def test_add_item(self):
        cart = Cart()
        item = {"name": "Burger", "price": 10.99, "quantity": 10}
        cart.add_item(item, 2)
        self.assertEqual(cart.items["Burger"]["quantity"], 2)

    def test_remove_item(self):
        cart = Cart()
        item = {"name": "Burger", "price": 10.99, "quantity": 10}
        cart.add_item(item, 2)
        cart.remove_item("Burger")
        self.assertNotIn("Burger", cart.items)

# test_order.py
import unittest
from order import Order
from cart import Cart

class TestOrder(unittest.TestCase):
    def test_calculate_total(self):
        cart = Cart()
        item1 = {"name": "Burger", "price": 10.99, "quantity": 2}
        item2 = {"name": "Fries", "price": 2.99, "quantity": 3}
        cart.add_item(item1, 2)
        cart.add_item(item2, 3)
        order = Order(cart)
        self.assertEqual(order.calculate_total(), 10.99*2 + 2.99*3)

# test_main.py
import unittest
from main import main

class TestMain(unittest.TestCase):
    def test_main(self):
        # This test is not possible due to the interactive nature of the main function
        # However, we can test the individual functions
        pass

if __name__ == "__main__":
    unittest.main()