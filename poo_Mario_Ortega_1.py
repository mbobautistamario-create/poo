#Ejercicio 1
"""Realizar un programa que conste de una clase llamada Alumno que tenga como atributos el nombre y la nota
del alumno. Definir los métodos para inicializar sus atributos, imprimirlos y mostrar un mensaje con el
resultado de la nota y si ha aprobado o no."""

class alumno:
    aprovado = 4
    def __init__(self):
        self.nota = int(input("ingrese la nota sacada por el alumno "))
        self.nombre = input("ingrese el nombre del alumno ")
    def aprobado(self):
        if self.nota >= self.aprovado:
            resultado = "aprobado"
        else:
            resultado = "desaprobado"
        return resultado
    def muestro(self, resultado):
        print("el alumno: ", self.nombre, "saco la nota:", self.nota, "por lotanto el alumno esta", resultado)
alu = alumno()
alu.aprobado()
alu.muestro(alu.aprobado())