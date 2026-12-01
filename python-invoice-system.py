# Author: Thito Cruz

# These lines are creating a function that prints the customer's and product's name.
def get_customer_details(name, product):
    print("Customer name:", name)
    print("Product:", product)

# These lines calculate the subtotal.
def calculate_subtotal(unit_price, quantity):
   return unit_price * quantity

# These lines calculate the amount of discount received.
def get_discount_rate(subtotal):
    if 50 <= subtotal < 100:
        return 0.05
    elif 100 <= subtotal < 200:
        return 0.10
    elif 200 <= subtotal:
        return 0.15
    else:
        return 0

# This function calculates the amount after discount
def calculate_final_total(subtotal, discount_rate):
    return subtotal - (subtotal * discount_rate)

def check_payment(amount_paid, amount_due):
    if amount_due < amount_paid:
        print(f"Payment Received: €{amount_paid:.2f}")
        print(f"Change: €{amount_paid - amount_due:.2f}")
    elif amount_due == amount_paid:
        print(f"Payment Received in Full: €{amount_paid:.2f}")
    elif amount_paid < amount_due:
        while amount_paid < amount_due:
            print("Insufficient payment. Amount due:", "€", round(amount_due - amount_paid, 2))
            amount_paid = float(input("Enter the correct amount: €"))
    else:
        print("Payment Invalid")

# This function prints the receipt
def print_receipt(unit_price, quantity):
    print("="*40)
    print("="*4, "SMART SALES - CUSTOMER RECEIPT", "="*4)
    get_customer_details(name, product)
    print("="*40)
    print(f"Price: €{unit_price:.2f}")
    print("Quantity:", quantity)
    print(f"Subtotal: €{calculate_subtotal(unit_price, quantity):.2f}")
    print("="*40)
    print(f"Total price after discount: €{calculate_final_total(subtotal, discount_rate):.2f}")
    print("="*40)
    check_payment(amount_paid, amount_due)
    print("="*7, "Thank Your For Shopping!", "="*7)
    print("="*40)

# Asking for necessary inputs to be used in the functions
name = input("Your name: ")
product = input("Product you are buying: ")
unit_price = float(input("Price: €"))
quantity = int(input("Quantity: "))

# Defining the parameters of the functions
subtotal = calculate_subtotal(unit_price, quantity)
discount_rate = get_discount_rate(subtotal)
amount_due = calculate_final_total(subtotal, discount_rate)
total = round(calculate_final_total(subtotal, discount_rate))

print(f"Subtotal:{subtotal:.2f}")
print(f"Total:{total:.2f}")

# Asks for the amount paid after the total is shown
amount_paid = float(input("Enter payment €"))

# Calls the function that prints the receipt
print_receipt(round(unit_price, 2), quantity)
