#Ejercicio 2
"""Realizar un programa que tenga una clase Persona con las siguientes características. La clase tendrá como
atributos el nombre y la edad de una persona. Implementar los métodos necesarios para inicializar los
atributos, mostrar los datos e indicar si la persona es mayor de edad o no."""
class persona:
    mayor = 50
    def __init__(self):
        self.nombre = input("ingrese el nombre de la persona ")
        self.edad = int(input("ingrese la edad de la persona "))
    def calculo(self):
        if self.edad > self.mayor:
            resultado = "mayor"
        else:
            resultado = "joven"
        return resultado
    def muestro(self, resultado):
        print("la pertsona ", self.nombre, "con la edad de ", self.edad, "es", resultado)
per = persona()
per.calculo()
per.muestro(per.calculo())