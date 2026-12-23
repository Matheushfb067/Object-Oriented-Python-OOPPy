# Crie a classe Produto, onde podemos cadastrar nome e o preço.
# Crie também um método que mostre uma etiqueta de preço do produto.
# --------------------------------------------------------------------
# Create the Product class, where we can register name and price.
# Also create a method that displays a price tag for the product.

from rich import print
from rich.table import Table
from rich.traceback import install

install()

class Product():
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def price_tag(self): 
        table = Table(title="Product")
        table.add_column("Name", justify="center")
        table.add_column("Price", justify="center")
        table.add_row(self.name, f"R$ {self.price}")
        return table

p1 = Product("Ketchup", 5.00)
p2 = Product("Laptop", 5.200)

print(p1.price_tag())
print()
print(p2.price_tag())