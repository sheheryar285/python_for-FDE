"""
Practice: values, variables and types
Five problems, each harder than the last.
"""
# Problem 1: Delivery charge
# ------------------------------------------------------------
customer = "Karachi Crafts"
quantity = 3
price_per_lamp = 2400
delivery_charge = 350

order_total = quantity * price_per_lamp + delivery_charge

print(order_total)
print(type(order_total))


# Problem 2: Sales tax
subtotal = 7200
tax_rate = 0.18  # 18 / 100 = 18%

tax_amount = subtotal * tax_rate
total_with_tax = subtotal + tax_amount

print(tax_amount)
print(total_with_tax)
print(type(tax_amount))


# Problem 3: Splitting a bill
bill_total = 4750
friends = 4

share = bill_total / friends
whole_rupees = bill_total // friends
left_over = bill_total % friends

print("Each person's share:", share)
print("Whole rupees per person:", whole_rupees)
print("Rupees left over:", left_over)


# Problem 4: Discount and tax
phone_price = 15000
discount_rate = 0.10
tax_rate = 0.18

# Discount first, then tax
discounted_price = phone_price - phone_price * discount_rate
discount_then_tax = discounted_price + discounted_price * tax_rate

# Tax first, then discount
taxed_price = phone_price + phone_price * tax_rate
tax_then_discount = taxed_price - taxed_price * discount_rate

print("Discount then tax:", discount_then_tax)
print("Tax then discount:", tax_then_discount)

# Both give the same answer because the price is multiplied
# by 0.90 and 1.18. Changing the multiplication order does not
# change the mathematical result, assuming no intermediate rounding.


# Problem 5: Packing boxes
items = 23
box_capacity = 6
cost_per_box = 120

full_boxes = items // box_capacity
items_left_over = items % box_capacity
total_boxes = (items + box_capacity - 1) // box_capacity
shipping_cost = total_boxes * cost_per_box

print("Full boxes:", full_boxes)
print("Items left over:", items_left_over)
print("Total boxes needed:", total_boxes)
print("Shipping cost:", shipping_cost)


# Practice: Working with text

# Problem 1: Clean up a name
raw_name = " aMNA rAZA "
name = raw_name.strip().title()

print(f"Welcome, {name}! Your name has {len(name)} characters.")


# Problem 2: Clean an email
raw_email = " Ali.Khan@GMAIL.com "
email = raw_email.strip().lower()

print(f"Email: {email} ({len(email)} characters)")


# Problem 3: A receipt line
raw_item = " wireless MOUSE "
item = raw_item.strip().title()
price = 2499
quantity = 3
total = price * quantity

# : adds a format specification; , adds thousands separators.
print(f"{item} x{quantity} = Rs {total:,}")


# Problem 4: Order codes
raw_code = " ord-2024-0042 "
order_code = raw_code.strip().replace("-", "").upper()

print(f"Order {order_code} has {len(order_code)} characters")


# Problem 5: Usernames
first = " bilal "
last = "QURESHI "
city = "lahore"

# [0:3] takes the first three characters (indices 0, 1 and 2).
city_prefix = city.strip().lower()[0:3]
username = f"{first.strip().lower()}.{last.strip().lower()}_{city_prefix}"

print(username)


# Practice: Lists and dictionaries
# All five problems solved without loops.


# Problem 1: A product record
prices = [850, 1200, 400]

print("Last price:", prices[-1])
print("Sum of prices:", sum(prices))

product = {
    "name": "Desk Lamp",
    "price": 850,
    "in_stock": True,
}

product["in_stock"] = False
print(product["name"])


# Problem 2: A week of sales
sales = [18500, 22300, 19800, 25400, 31200, 42800, 38600]

weekly_total = sum(sales)
daily_average = weekly_total / len(sales)

# :,.0f adds commas and displays no decimal places.
print(f"Monday's sales: Rs {sales[0]:,.0f}")
print(f"Sunday's sales: Rs {sales[-1]:,.0f}")
print(f"Weekly total: Rs {weekly_total:,.0f}")
print(f"Daily average: Rs {daily_average:,.0f}")

# max() returns the largest value; min() returns the smallest.
print(f"Best day's sales: Rs {max(sales):,.0f}")
print(f"Worst day's sales: Rs {min(sales):,.0f}")


# Problem 3: Stock levels
stock = {
    "pens": 120,
    "notebooks": 45,
    "staplers": 8,
}

stock["notebooks"] = stock["notebooks"] - 30
stock["markers"] = 60

# len() counts the dictionary's keys, not the total stock units.
print("Number of products:", len(stock))
print(stock)


# Problem 4: A list of orders
orders = [
    {"id": "A101", "customer": "Noor Foods", "total": 4500},
    {"id": "A102", "customer": "Karachi Crafts", "total": 12800},
    {"id": "A103", "customer": "City Books", "total": 2300},
]

# Index 1 selects the second order.
print("Second order's customer:", orders[1]["customer"])

# Apply a Rs 500 discount to the third order.
orders[2]["total"] = orders[2]["total"] - 500

# append() adds an item to the end of a list.
orders.append(
    {"id": "A104", "customer": "Lahore Mart", "total": 6100}
)

print(
    f"{len(orders)} orders. "
    f"The first is {orders[0]['id']} and the last is {orders[-1]['id']}."
)


# Problem 5: A customer profile
customer = {
    "name": "Noor Foods",
    "address": {"city": "Karachi", "area": "Clifton"},
    "order_totals": [4500, 12800, 2300],
}

print("Customer's city:", customer["address"]["city"])
print("Number of orders:", len(customer["order_totals"]))
print(f"Total spent: Rs {sum(customer['order_totals']):,}")

customer["order_totals"].append(6100)
print(f"New total spent: Rs {sum(customer['order_totals']):,}")

# Uncomment the next line to try accessing a missing key.
# It raises KeyError: 'phone' and stops the program.
# print(customer["phone"])

# get() returns the fallback value when the key is missing.
print(customer.get("phone", "No phone number"))

# Problem 2: Clean an email
raw_email = " Ali.Khan@GMAIL.com "
email = raw_email.strip().lower()

print(f"Email: {email} ({len(email)} characters)")

# Day_2_thursday 
marks = 80

if marks >= 80:
    print("A")
elif marks >= 65:
    print("B")
elif marks >= 50:
    print("C")
else:
    print("Fail")

stock = 12
quantity = 5

if quantity <= 0:
    print("Invalid quantity")
elif quantity > stock:
    print(f"Only {stock} left in stock")
else:
    remaining = stock - quantity
    print(f"Confirmed. {remaining} left after this order")


    #Shipping -rule 

    weight_kg = 5
order_total = 8000
city = " karachi "

city = city.strip().lower()

if order_total > 10000:
    shipping_charge = 0

elif city in ["karachi", "lahore", "islamabad"]:
    if weight_kg <= 5:
        shipping_charge = 200
    else:
        shipping_charge = 400

else:
    if weight_kg <= 5:
        shipping_charge = 350
    else:
        shipping_charge = 700


#For looop 


orders = [
    {"id": "A101", "total": 4500, "status": "delivered"},
    {"id": "A102", "total": 12800, "status": "pending"},
    {"id": "A103", "total": 2300, "status": "delivered"},
]

for order in orders: 
    print(orders)


    #practice 1-4
    
    
    
    orders = [
    {"id": "A101", "total": 4500, "status": "delivered"},
    {"id": "A102", "total": 12800, "status": "pending"},
    {"id": "A103", "total": 2300, "status": "delivered"},
]

delivered_revenue = 0

for order in orders:
    if order["status"] == "delivered":
        delivered_revenue += order["total"]

print(f"Delivered revenue: Rs {delivered_revenue:,}")


#2 numbered ITEMS 
prices = [850, 1200, 400, 3100, 650]

item_number = 0
total = 0
expensive_count = 0

for price in prices:
    item_number += 1
    print(f"Item {item_number}: Rs {price:,}")

    total += price

    if price > 1000:
        expensive_count += 1

print(f"Total: Rs {total:,}")
print(f"Items costing more than Rs 1,000: {expensive_count}")




#Biggest order — max() ke baghair
orders = [
    {"id": "A101", "total": 4500, "status": "delivered"},
    {"id": "A102", "total": 12800, "status": "pending"},
    {"id": "A103", "total": 2300, "status": "delivered"},
]

# Step 1: Check whether the list is empty.
if not orders:
    print("No orders available")
else:
    # Step 2: Start with the first order as the biggest so far.
    biggest_order = orders[0]

    # Step 3: Compare each order with the biggest so far.
    for order in orders:
        if order["total"] > biggest_order["total"]:
            # Step 4: Keep the current order if its total is higher.
            biggest_order = order

    # Step 5: Print the winning order's ID and total.
    print(
        f"Biggest order: {biggest_order['id']} "
        f"(Rs {biggest_order['total']:,})"
    )

    orders = [
    {"customer": "Noor Foods", "total": 4500},
    {"customer": "Karachi Crafts", "total": 12800},
    {"customer": "Noor Foods", "total": 2300},
    {"customer": "Bilal Traders", "total": 7600},
    {"customer": "Karachi Crafts", "total": 3900},
    {"customer": "Noor Foods", "total": 6100},
]

# Step 1: Create an empty dictionary for customer totals.
customer_totals = {}

# Step 2: Read each order.
for order in orders:
    customer = order["customer"]
    amount = order["total"]

    # Step 3: Give a new customer an initial total of zero.
    if customer not in customer_totals:
        customer_totals[customer] = 0

    # Step 4: Add this order's amount to the customer's total.
    customer_totals[customer] += amount

# Step 5: Print each customer and their total spend.
for customer, total in customer_totals.items():
    print(f"{customer}: Rs {total:,}")

    for i in range(5):
        print(i)


        orders = [
            {"id": "A101", "total": 4500, "status": "delivered"},
            {"id": "A102", "total": 12800, "status": "pending"},
            {"id": "A103", "total": 2300, "status": "delivered"},
        ]
        
        delivered_revenue = 0
        
        for order in orders:
            if order["status"] == "delivered":
                delivered_revenue += order["total"]
        
        print(f"Delivered revenue: Rs {delivered_revenue:,}")
        
        orders = [
            {"id": "A101", "total": 4500, "status": "delivered"},
            {"id": "A102", "total": 12800, "status": "pending"},
            {"id": "A103", "total": 2300, "status": "delivered"},
        ]
        
        delivered_revenue = 0
        
        for order in orders:
            if order["status"] == "delivered":
                delivered_revenue += order["total"]
        
        print(f"Delivered revenue: Rs {delivered_revenue:,}")
        


        ###Function####


        # ============================================================
# PROBLEM 1: Formatting rupees
# ============================================================

# Step 1: Define a function that accepts an amount.
# Step 2: Return text with commas and no decimal places.
def format_rupees(amount):
    return f"Rs {amount:,.0f}"


# Step 3: Call the function with three different arguments.
print(format_rupees(12800))    # Expected: Rs 12,800
print(format_rupees(999))      # Expected: Rs 999
print(format_rupees(1250000))  # Expected: Rs 1,250,000

# Step 4: Use the returned text inside a customer message.
print(f"Noor Foods owes {format_rupees(11520)}")
# Expected: Noor Foods owes Rs 11,520


# ============================================================
# PROBLEM 2: Return or print?
# ============================================================

# Step 1: Define a function with a default tax rate of 18%.
# Step 2: Calculate the tax and return the subtotal plus tax.
def add_tax(subtotal, rate=0.18):
    tax = subtotal * rate
    return subtotal + tax


# Step 3: Test the default rate and a custom rate.
default_total = add_tax(7200)
custom_total = add_tax(7200, 0.05)

print(default_total)  # Expected: 8496.0
print(custom_total)   # Expected: 7560.0


# Step 4: Create another version that prints instead of returning.
def add_tax_print(subtotal, rate=0.18):
    tax = subtotal * rate
    print(subtotal + tax)


# Step 5: Store the result of each call, then print that result.
result_one = add_tax_print(7200)  # Prints: 8496.0
print(result_one)                # Prints: None

result_two = add_tax_print(7200, 0.05)  # Prints: 7560.0
print(result_two)                      # Prints: None

# WHY?
# print() displays a value on the screen.
# return sends a value back to the code that called the function.
# add_tax_print() has no return statement, so it returns None.
# Therefore, result_one and result_two both contain None.


# ============================================================
# PROBLEM 3: Shipping as a function
# ============================================================

# Step 1: Accept the weight and city.
# Step 2: Clean the city by removing outer spaces and lowercasing.
# Step 3: Choose the base charge according to the city.
# Step 4: Double the charge if the weight is over 5 kg.
# Step 5: Return the charge as a number.
def shipping_charge(weight_kg, city):
    city = city.strip().lower()

    if city in ["karachi", "lahore", "islamabad"]:
        charge = 200
    else:
        charge = 350

    if weight_kg > 5:
        charge = charge * 2

    return charge


# Step 6: Test four combinations and format each returned charge.
print(f"Shipping to Karachi: {format_rupees(shipping_charge(5, ' karachi '))}")
# Expected: Shipping to Karachi: Rs 200

print(f"Shipping to Lahore: {format_rupees(shipping_charge(6, 'Lahore'))}")
# Expected: Shipping to Lahore: Rs 400

print(f"Shipping to Multan: {format_rupees(shipping_charge(5, 'Multan'))}")
# Expected: Shipping to Multan: Rs 350

print(f"Shipping to Multan: {format_rupees(shipping_charge(6, 'Multan'))}")
# Expected: Shipping to Multan: Rs 700


# ============================================================
# PROBLEM 3 EXTENSION: Add the free-shipping rule
# ============================================================

# Step 1: Add order_total as a third parameter.
# Step 2: Return zero immediately for orders over Rs 10,000.
# Step 3: Otherwise, reuse the shipping_charge() function above.
# A separate name keeps both versions available for practice.
def shipping_charge_with_total(weight_kg, city, order_total):
    if order_total > 10000:
        return 0

    return shipping_charge(weight_kg, city)


# Step 4: Test an order above the free-shipping threshold.
print(
    f"Shipping to Multan: "
    f"{format_rupees(shipping_charge_with_total(8, 'Multan', 12000))}"
)
# Expected: Shipping to Multan: Rs 0

# Step 5: Test exactly Rs 10,000: shipping is NOT free.
print(
    f"Shipping to Karachi: "
    f"{format_rupees(shipping_charge_with_total(5, ' karachi ', 10000))}"
)
# Expected: Shipping to Karachi: Rs 200



total = 6200
city = "  lahore "  # User input with accidental spaces and capital letter

# .strip() removes spaces from ends, .lower() converts "Lahore" to "lahore"
if total >= 6300 and city == "karachiii":
    print("free delivery")
else:
    print("Delivery charge: Rs 350.")



pwd
ls -a