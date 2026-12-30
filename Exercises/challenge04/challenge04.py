# Crie a classe Livro, que vai simular a passagem de páginas de um livro,
# considerando também se o usuário chegou ao fim da leitura.
# --------------------------------------------------------------------
# Create the Book class, which will simulate turning the pages of a book,
# also taking into account whether the user has reached the end of the reading.

from rich import print
from rich.traceback import install

install()

class Book():
    def __init__(self, title, num_pages): # Constructor
        self.title = title 
        self.num_pages = num_pages
        self.actual_page = 1

        print(f"You have just opened the book [bold yellow]{self.title}[/], which has [bold cyan]{self.num_pages}[/] pages.")

    def advance_pages(self, quantity):
        self.actual_page += quantity

        if self.actual_page >= self.num_pages:
            self.actual_page = self.num_pages
            print(f"[bold red]You have reached the end of the book [bold orange3]{self.title}[/].[/]")
        else: 
            print(f"You advanced [bold yellow]{quantity}[/] and are now on page [bold cyan]{self.actual_page}[/].")

print()
book1 = Book("The Little Prince", 96)
book1.advance_pages(5)
book1.advance_pages(5)
book1.advance_pages(100)
print()