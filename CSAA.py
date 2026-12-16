from abc import ABC, abstractmethod

class Payment(ABC):

    def __init__(self, customer_name, food_item, quantity, unit_price):
        self.__customer_name = customer_name
        self.__food_item = food_item
        self.__quantity = quantity
        self.__unit_price = unit_price

    def get_customer_name(self):
        return self.__customer_name

    def get_food_item(self):
        return self.__food_item

    def get_quantity(self):
        return self.__quantity

    def get_unit_price(self):
        return self.__unit_price

    def get_total_amount(self):
        return self.__quantity * self.__unit_price

    @abstractmethod
    def process_payment(self):
        pass

class CashPayment(Payment):

    def __init__(self, customer_name, food_item, quantity, unit_price, cash_received):
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.__cash_received = cash_received

    def get_payment_method(self):
        return "Cash"

    def get_payment_details(self):
        return f"Cash Received: PHP {self.__cash_received:.2f}"

    def process_payment(self):
        total_amount = self.get_total_amount()
        change = self.__cash_received - total_amount

        print("Cash payment successful!")
        print(f"Change: PHP {change:.2f}")

class GCashPayment(Payment):

    def __init__(self, customer_name, food_item, quantity, unit_price, reference_number):
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.__reference_number = reference_number

    def get_payment_method(self):
        return "GCash"

    def get_payment_details(self):
        return f"Reference Number: {self.__reference_number}"

    def process_payment(self):
        print("GCash payment successful!")
        print(f"Reference Number: {self.__reference_number}")

class CardPayment(Payment):

    def __init__(self, customer_name, food_item, quantity, unit_price, card_type):
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.__card_type = card_type

    def get_payment_method(self):
        return "Card"

    def get_payment_details(self):
        return f"Card Type: {self.__card_type}"

    def process_payment(self):
        print("Card payment successful!")
        print(f"Card Type: {self.__card_type}")

def display_menu():

    print("\n========== FOOD MENU ==========")
    print("1. Chicken Burger - PHP 120")
    print("2. Pepperoni Pizza - PHP 250")
    print("3. Carbonara - PHP 180")
    print("===============================")

def create_order(payment_type):

    print(f"\n--- {payment_type.upper()} ORDER ---")

    customer_name = input("Enter customer name: ")

    while True:
        try:
            food_selection = int(input("Select food item (1-3): "))

            if food_selection in [1, 2, 3]:
                break
            else:
                print("Invalid selection. Please choose 1, 2, or 3.")

        except ValueError:
            print("Please enter a valid number.")

    if food_selection == 1:
        food_item = "Chicken Burger"
        unit_price = 120

    elif food_selection == 2:
        food_item = "Pepperoni Pizza"
        unit_price = 250

    else:
        food_item = "Carbonara"
        unit_price = 180

    while True:
        try:
            quantity = int(input("Enter quantity: "))

            if quantity > 0:
                break
            else:
                print("Quantity must be greater than zero.")

        except ValueError:
            print("Please enter a valid integer.")

    total_amount = quantity * unit_price

    print(f"Total Amount: PHP {total_amount:.2f}")

    if payment_type == "Cash":

        while True:
            try:
                cash_received = float(input("Enter cash received: PHP "))

                if cash_received >= total_amount:
                    return CashPayment(
                        customer_name, food_item, quantity,
                        unit_price, cash_received
                    )

                else:
                    print("Insufficient cash. Please enter an amount equal to or greater than the total.")

            except ValueError:
                print("Please enter a valid amount.")

    elif payment_type == "GCash":

        reference_number = input("Enter GCash reference number: ")

        return GCashPayment(
            customer_name, food_item, quantity,
            unit_price, reference_number
        )

    elif payment_type == "Card":

        while True:
            card_type = input("Enter card type (Visa/Mastercard): ").strip().lower()

            if card_type == "visa":
                card_type = "Visa"
                break

            elif card_type == "mastercard":
                card_type = "Mastercard"
                break

            else:
                print("Invalid card type. Please enter Visa or Mastercard.")

        return CardPayment(
            customer_name, food_item, quantity,
            unit_price, card_type
        )

print("========================================")
print("    FOOD ORDERING AND PAYMENT SYSTEM")
print("========================================")

display_menu()

orders = []

orders.append(create_order("Cash"))
orders.append(create_order("GCash"))
orders.append(create_order("Card"))

print("\n========================================")
print("             ORDER SUMMARY")
print("========================================")

for a in orders:

    print(f"\nCustomer: {a.get_customer_name()}")
    print(f"Food Item: {a.get_food_item()}")
    print(f"Quantity: {a.get_quantity()}")
    print(f"Unit Price: PHP {a.get_unit_price():.2f}")
    print(f"Total Amount: PHP {a.get_total_amount():.2f}")
    print(f"Payment Method: {a.get_payment_method()}")
    print(f"Payment Details: {a.get_payment_details()}")

    a.process_payment()
