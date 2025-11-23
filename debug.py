from order import Order
from coffee import Coffee
from customer import Customer

c1 = Customer("Tecla")
c2 = Customer("Essy")
c3 = Customer("Yian")

cof1 = Coffee("Latte")
cof2 = Coffee("Cappuccino")
cof3 = Coffee("Espresso")

o1 = Order(c1, cof1, 4.5)
o2 = Order(c1, cof2, 3.0)
o3 = Order(c2, cof1, 5.0)
o4 = Order(c3, cof3, 2.5)
o5 = Order(c2, cof2, 3.5)
o6 = Order(c1, cof3, 4.0)   

print(f"{c1.name} has spent a total of ${c1.total_spent():.2f} on {c1.num_orders()} orders.")
print(f"{cof1.name} has been ordered {cof1.num_orders()} times with an average price of ${cof1.average_price():.2f}.")

print (f"Average order price for {c2.name} is ${c2.average_order_price():.2f}.")
print (f"Average order price for {c3.name} is ${c3.average_order_price():.2f}.")

most_aficionado_customer = Customer.most_aficionado(cof1)
if most_aficionado_customer:
    print(f"The most aficionado customer for {cof1.name} is {most_aficionado_customer.name}.")
else:
    print(f"There is no aficionado customer for {cof1.name}.")




