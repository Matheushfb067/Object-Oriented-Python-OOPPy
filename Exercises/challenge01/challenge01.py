# Crie a classe Funcionario, onde podemos cadastrar nome, setor e cargo. 
# Crie também um método que permita ao funcionário se apresentar.
# --------------------------------------------------------------------
# Create the Employee class, where we can register name,
# department, and role/job title. Also create a method
# that allows the employee to introduce themselves.

from rich import print
from rich.traceback import install
install()

class Employee():
    def __init__(self, name, department, job):
        self.name = name
        self.department = department
        self.job = job

    def employee_intrduce(self):
        return (
            f"Hi! My name is [bold cyan]{self.name}[/]"
            f" working as a [bold blue]{self.job}[/]"
            f" in [bold yellow]{self.department}[/]"
        )

employee = Employee("Jon Snow", "Wall", "Night's Watch")
print(employee.employee_intrduce())