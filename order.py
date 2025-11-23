class Order:
    all = []

    def __init__(self, customer, coffee, price=float):
        self.customer = self._validate_customer(customer)
        self.coffee = self._validate_coffee(coffee)
        self.price = self._validate_price(price)
        Order.all.append(self)
        

    def _validate_customer(self, customer):
        from customer import Customer
        if isinstance(customer, Customer):
            return self.customer
        else:
            raise ValueError("customer must be a Customer instance.")

    def _validate_coffee(self, coffee):
        from coffee import Coffee
        if isinstance(coffee, Coffee):
            return self.coffee
        else:
            raise ValueError("coffee must be a Coffee instance.")

    def _validate_price(self, price):
        if isinstance(price, (int, float)) and 1.0 <= price <= 10.0:
            return self.price
        else:
            raise ValueError("price must be a number between 1.0 and 10.0.")


    