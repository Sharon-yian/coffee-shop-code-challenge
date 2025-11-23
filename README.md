## coffe shop code challenge 

This is a complete object-oriented Python application  a coffee shop with three core entities: Customer, Coffee, and Order.

# files created
-customer.py 
-coffee.py
-order.py

This project demonstrates:
- Class design and encapsulation
- Object relationships 
- Property validation with setters
- Aggregate and association methods
- Class methods
- Error handling with exceptions
- Clean, PEP 8-compliant code


## Classes & Relationships

-A Customer has many Orders
-A Coffee has many Orders
-An Order belongs to one Customer and one Coffee
-Customer and Coffee have a many-to-many relationship through the Order


 # Customer

Validated name (1–15 characters)
orders() → all orders
coffees() → unique coffees ordered
create_order(coffee, price) → creates new order
most_aficionado(coffee) → class method returns customer who spent most on a coffee

 # Coffee

Validated name (≥3 characters)
orders() → all orders for this coffee
customers() → unique customers who ordered it
num_orders() → total orders count
average_price() → average price across all orders

# Order

Validated price (1.0 ≤ price ≤ 10.0)
Belongs to one Customer and one Coffee
Immutable customer, coffee, and price after creation