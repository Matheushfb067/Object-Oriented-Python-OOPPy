''' 
    Objetos são variaveis evoluidas... 
    "Objetos são variaveis que além de guardar dados podem manipular esses dados"
'''

# Declaração da Classe -> molde/forma do meu objeto
class Jedi: 
    def __init__(self): # Contrutor
        # Atributos
        self.name = ""
        self.age = 0

    # Métodos de Instacias
    def birthday(self): 
        self.age += 1

    def message(self):
        return f"{self.name} is a Jedi and have {self.age} years old. "

'''
    Em python orientado a objetos, a criação de um objeto leva o nome da classe 
    seguida de parenteses como um método como no exemplo abaixo, os parenteses aqui 
    são a chamada instanciação da classe, já que um objeto é uma instancia de uma 
    classe. O momento de instanciação é a chamada do método contrutor.
'''

# Pode-se criar inumeros objetos a partir da mesma classe 

s1 = Jedi() # s1 = objeto e Student() = Classe instanciada

s1.name = "Analkin Skywalker"
s1.age = 23
s1.birthday()

print(s1.message())

s2 = Jedi()
s2.name = "Obi-Wan Kenoby"
s2.age = 42

print(s2.message())