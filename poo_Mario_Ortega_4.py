#Ejercicio 4
"""Realizar un programa en el cual se declaren dos valores enteros por teclado utilizando el método __init__.
Calcular después la suma, resta, multiplicación y división. Utilizar un método para cada una e imprimir los
resultados obtenidos. Llamar a la clase Calculadora."""
class calculadora:
    def __init__(self):
        self.val1 = int(input("ingrese el primer valor: "))
        self.val2 = int(input("ingrese el segundo valor: "))
    def suma(self):
        suma = self.val1 + self.val2
        return suma
    def resta(self):
        resta = self.val1 - self.val2
        return resta
    def multi(self):
        multiplicacion = self.val1 * self.val2
        return multiplicacion
    def divi(self):
        divicion = self.val1 / self.val2
        return divicion
    def muestro(self):
        print("la suma es: ", self.suma())
        print("la resta es: ", self.resta())
        print("la multiplicacion es: ", self.multi())
        print("la divicion es: ", self.divi())
cal = calculadora()
cal.muestro()