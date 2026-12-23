from rich import print
from rich.panel import Panel # Permine criar paineis usando o rich

box = Panel("This is a Panel of Examples", title="Message", style="blue", width=35)
print(box)