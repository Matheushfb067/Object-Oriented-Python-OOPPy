from rich import print
from rich.traceback import install # Personaliza mensagens de erro
install() # Metodo que faz o rich monitorar o código para pegar os erros quando ocorrerem

def division(x, y):
    return x / y

print(division(50, 0))