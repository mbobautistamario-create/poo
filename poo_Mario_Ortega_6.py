#Ejercicio 6
"""En un banco tienen clientes que pueden hacer depósitos y extracciones de dinero. El banco requiere también al
final del día calcular la cantidad de dinero que se ha depositado.
Se deberán crear dos clases, la clase cliente y la clase banco. La clase cliente tendrá los atributos nombre y
cantidad y los métodos __init__, depositar, extraer, mostrar_total.
La clase banco tendrá como atributos 3 objetos de la clase cliente y los métodos __init__, operar y
deposito_total."""
class Cliente:
    def __init__(self, nombre, cantidad):
        self.nombre = nombre
        self.cantidad = cantidad
    def menu(self):
        accion = input(self.nombre + " ¿desea realizar una operación? (si/no): ")
        if accion == "si":
            bucle = True
            while bucle:
                print("1 depositar")
                print("2 extraer")
                print("3 mostrar total")
                print("4 salir")
                opcion = input("Seleccione una opción: ")
                if opcion == "1": self.depositar()
                elif opcion == "2": self.extraer()
                elif opcion == "3": self.mostrar_total()
                elif opcion == "4": bucle = False
                else: print("opción no válida")
    def depositar(self):
        monto = int(input("ingrese el monto "))
        self.cantidad = self.cantidad + monto
        return self.cantidad
    
    def extraer(self):
        monto = int(input("ingrese el monto "))
        if monto <= self.cantidad:
            self.cantidad = self.cantidad - monto
        else:
            print(self.nombre, "no tiene suficiente dinero para extraer", monto)
    def mostrar_total(self):
        print(self.nombre,  "tiene un total de: ", self.cantidad)

class Banco:
    def __init__(self, cliente1, cliente2, cliente3):
        self.cliente1 = cliente1
        self.cliente2 = cliente2
        self.cliente3 = cliente3
        clientes = [cliente1, cliente2, cliente3]

    def operar(self):
        self.cliente1.menu()
        self.cliente2.menu()
        self.cliente3.menu()

    def deposito_total(self):
        total_depositado = self.cliente1.cantidad + self.cliente2.cantidad + self.cliente3.cantidad
        print("El total de dinero depositado en el banco es:", total_depositado)

cliente1 = Cliente(input("ingrese el nombre: "), int(input("ingrese la cantidad: ")))
cliente2 = Cliente(input("ingrese el nombre: "), int(input("ingrese la cantidad: ")))
cliente3 = Cliente(input("ingrese el nombre: "), int(input("ingrese la cantidad: ")))
banco = Banco(cliente1, cliente2, cliente3)
banco.operar()
banco.deposito_total()