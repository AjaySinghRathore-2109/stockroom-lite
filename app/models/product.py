class Product:

    def __init__(
        self,
        product_id: int,
        name: str,
        price: float,
        quantity: int
    ):

        if price < 0:
            raise ValueError("Price cannot be negative")

        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def add_stock(self, amount: int):

        if amount <= 0:
            raise ValueError("Stock addition must be positive")

        self.quantity += amount

    def remove_stock(self, amount: int):

        if amount <= 0:
            raise ValueError("Stock removal must be positive")

        if amount > self.quantity:
            raise ValueError("Insufficient stock")

        self.quantity -= amount

    def display_product(self):

        print(f"Product ID: {self.product_id}")
        print(f"Product Name: {self.name}")
        print(f"Price: {self.price}")
        print(f"Available Quantity: {self.quantity}")