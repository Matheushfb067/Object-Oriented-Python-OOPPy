# Crie a classe Churrasco, onde seja possível informar quantas pessoas vão
# participar e mostre quanto de carne deve ser comprado, o custo total
# do churrasco e o preço por pessoa. Considere o consumo padrão de 400g
# por pessoa e o preço do quilo da carne de R$ 82,40.
# --------------------------------------------------------------------
# Create the Barbecue class, where it is possible to specify how many
# people will attend and display how much meat should be bought, the
# total cost of the barbecue, and the price per person. Assume a standard
# consumption of 400g per person and a meat price of R$ 82.40 per kg.

from rich import print
from rich.panel import Panel
from rich.traceback import install
install()

class Barbcue():
    # Class Atributes
    CONSUMPTION_PER_PERSON:float = 0.400 # :float -> especifies that the value is a floating-point type
    PRICE_KG:float = 82.40 # :float -> especifies that the value is a floating-point type

    def __init__(self, title, number_people):
        # Instance Attributes
        self.title = title
        self.number_people = number_people

    def __str__(self):
        return f"This is {self.title}, with {self.number_people} people"

    def calculate_total_meat(self) -> float: # -> float -> indicates that the function`s retunr value will always be of a floating-point type` 
        return self.number_people * Barbcue.CONSUMPTION_PER_PERSON 

    def calculate_total_cost(self) -> float: # -> float -> indicates that the function`s retunr value will always be of a floating-point type` 
        return self.calculate_total_meat() * Barbcue.PRICE_KG

    def calculate_cost_per_person(self) -> float: # -> float -> indicates that the function`s retunr value will always be of a floating-point type` 
        return self.calculate_total_cost() / self.number_people

    def analysis(self):
        content = f"Analyzing [bold cyan]{self.title}[/] with [bold blue]{self.number_people}[/] people participating"
        content += f"\nEach person will eat [bold cyan]{Barbcue.CONSUMPTION_PER_PERSON}Kg[/] and each kilogram coasts [bold blue]R${Barbcue.PRICE_KG:.2f}[/]"
        content += f"\nRecomending buying [bold cyan]{self.calculate_total_meat():.1f}kg[/] of meat"
        content += f"\nThe total coast of the barbcue will be [bold blue]R${self.calculate_total_cost():.2f}[/]"
        content += f"\nAnd the coast per person will be of [bold yellow]R${self.calculate_cost_per_person():.2f}[/]"
        panel = Panel(content, title = self.title, width=80)
        print(panel)

print()
b1 = Barbcue("Friends Barbcue", 15)
b1.analysis()
print()

print()
b2 = Barbcue("Company Barbcue", 46)
b2.analysis()
print()