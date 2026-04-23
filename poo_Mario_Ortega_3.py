#Ejercicio 3
"""Desarrollar un programa que cargue los datos de un triángulo. Implementar una clase con los métodos para
inicializar los atributos, imprimir el valor del lado con un tamaño mayor y el tipo de triángulo que es
(equilátero, isósceles o escaleno)."""
class Triangulo:
    def __init__(self):
        self.lado1 = int(input("ingrese el primer lado: "))
        self.lado2 = int(input("ingrese el segundo lado: "))
        self.lado3 = int(input("ingrese el tercer lado: "))
        self.lados = (self.lado1, self.lado2, self.lado3)
        self.triangulos = { "equilátero": self.lados[0] == self.lados[1] == self.lados[2],
                           "isósceles": self.lados[0] == self.lados[1] or self.lados[0] == self.lados[2] or self.lados[1] == self.lados[2],
                           "escaleno": self.lados[0] != self.lados[1] and self.lados[1] != self.lados[2] and self.lados[0] != self.lados[2]
                           }
    def calculo(self):
        
        lados = list(self.lados)
        triangulos = self.triangulos
        def _mayor_(lados):
            for i in range(len(lados)):
                for y in range(len(lados) - 1):
                    if lados[y] < lados[y + 1]:
                        lados[y], lados[y + 1] = lados[y + 1], lados[y]
                        self.mayor = lados[0]
        if triangulos["equilátero"]:  triangulo = "equilátero"
        elif triangulos["isósceles"]: triangulo = "isósceles"
        elif triangulos["escaleno"]: triangulo = "escaleno"
        return triangulo, _mayor_(lados)
    def muestro(self, calculo):
        triangulo, mayor = calculo
        try:
            print("el lado mas grande es:", self.mayor, "y es un: ", triangulo)
        except AttributeError:
            print("el lado mas grande es:", self.lado1, "y es un: ", triangulo)

tri = Triangulo()
tri.calculo()
tri.muestro(tri.calculo())