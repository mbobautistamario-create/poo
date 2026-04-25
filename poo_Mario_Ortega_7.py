#Ejercicio 7
"""Desarrollar un programa que conste de una clase padre Cuenta y dos subclases PlazoFijo y CajaAhorro. Definir
los atributos titular y cantidad y un método para imprimir los datos en la clase Cuenta. La clase CajaAhorro
tendrá un método para heredar los datos y uno para mostrar la información.
La clase PlazoFijo tendrá dos atributos propios, plazo e interés. Tendrá un método para obtener el importe del
interés (cantidad*interés/100) y otro método para mostrar la información, datos del titular plazo, interés y total
de interés.
Crear al menos un objeto de cada subclase."""
class Cuenta:
    def __init__(self, titular, cantidad):
        self.titular = titular
        self.cantidad = cantidad

    def imprimir_datos(self):
        print("el titular es:", self.titular)
        print("la cantidad es:", self.cantidad)


class CajaAhorro(Cuenta):
    def heredar_datos(self, titular, cantidad):
        super().__init__(titular, cantidad)

    def mostrar_informacion(self):
        print("información de la Caja de Ahorro:")
        self.heredar_datos(self.titular, self.cantidad)
        self.imprimir_datos()

class PlazoFijo(Cuenta):
    def __init__(self,titular, cantidad, plazo, interes):
        super().__init__(titular, cantidad)
        self.plazo = plazo
        self.interes = interes

    def obtener_interes(self):
        return self.cantidad * self.interes / 100

    def mostrar_informacion(self):
        print("información del Plazo Fijo:")
        self.imprimir_datos()
        print("plazo:", self.plazo)
        print("interés:", self.interes)
        print("total de interés:", self.obtener_interes())
caja_ahorro = CajaAhorro(input("ingrese el titular: "), int(input("ingrese la cantidad: ")))
plazo_fijo = PlazoFijo(input("ingrese el titular: "), int(input("ingrese la cantidad: ")), int(input("ingrese el plazo: ")), int(input("ingrese el interés: ")))
caja_ahorro.mostrar_informacion()
plazo_fijo.mostrar_informacion()