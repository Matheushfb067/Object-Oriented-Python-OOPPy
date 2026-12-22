# Declaração da Classe -> molde/forma do meu objeto
class Jedi: 
    # Tudo que colocamos dentro de Aspas triplas são as DocStrings -> usadas para documentar as classes
    '''
    "This class creates a new Jedi, who is a person that has a name and an age
     To create a new Jedi, use: 

     object = Jedi(name, age)"
    '''

    # passando nome e idade como parametro
    def __init__(self, name, age): # Contrutor/Inicializador
        # Atributos de instancia = parâmetros
        self.name = name
        self.age = age

    # Métodos de Instacias
    def birthday(self): 
        self.age += 1

    def __str__(self): # DUNDER METHOD
        return f"{self.name} is a Jedi and have {self.age} years old. "

# Pode-se criar inumeros objetos a partir da mesma classe 

s1 = Jedi("Analkin Skywalker", 23) # s1 = objeto e Student() = Classe instanciada
print(s1.__doc__) # __doc__ = DUNDER ATRIBUTE = Atribute with double underline 
s1.birthday()
print(s1)
print(s1.__dict__) # Exibe os dados no formato de Dicionario
print(s1.__class__) # Exibe a classe 
print()

s2 = Jedi("Obi-Wan Kenoby", 42)
print(s2)
print(s2.__getstate__()) # DUNDER METHOD que retorna um dicionario com os estados dos atributos

print()