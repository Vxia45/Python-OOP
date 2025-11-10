class Market_cart:
    def __init__(self):
        self.cart = []
        self.total = 0

    def add(self, product, price):
        self.cart.append((product, price))
        self.total += price

    def remove(self, product):
        for i in range(len(self.cart)):
            if self.cart[i][0] == product:
                self.total -= self.cart[i][1]
                self.cart.pop(i)
                break

    def __str__(self):
        cart_items = ', '.join([f"\n{product}: {price} lv" for product, price in self.cart])
        return f"Cart: {cart_items},\nTotal: {self.total}"
    
cart = Market_cart()

while True:
    product = input("Enter product name (or 'end' to finish): ")
    if product.lower() == "end":
        print(cart)
        break
    price = float(input("Enter product price: "))
    cart.add(product, price)

