from rich import print
from rich.table import Table

table = Table(title="Price List")

table.add_column("Name", justify="center", style="blue")
table.add_column("Value", justify="center", style="red")
table.add_row("Pencil", "R$1,50")
table.add_row("Eraser", "R$5,00")

print(table)