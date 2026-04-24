#Ejercicio 5
"""Realizar una clase que administre una agenda. Se debe almacenar para cada contacto el nombre,
 el teléfono y el email. Además deberá mostrar un menú con las siguientes opciones
● Añadir contacto
● Lista de contactos
● Buscar contacto
● Editar contacto
● Cerrar agenda"""
class Agenda:
    def __init__(self):
         #listas
         self.Contactos = {}
         self.Nombres = []
         self.Telefono = []
         self.gmail = []
         self.bucle = True
    def agregar_contacto(self):
        nombre = input("ingrese el nombre del contacto: ")
        telefono = input("ingrese el teléfono del contacto: ")
        gmail = input("ingrese el gmail del contacto: ")
        self.Contactos[nombre] = {"telefono": telefono, "gmail": gmail} 
        print("usted acaba de agregar a:" , nombre, "a su lista de contactos")
    def mostrar_contactos(self):
        if not self.Contactos:
            print("todavia no agendas a nadie")
        else:
            print(self.Contactos)
    def buscar_contacto(self):
        nombre = input("ingrese el nombre del contacto: ")
        if nombre in self.Contactos:
            print("contacto encontrado: ", self.Contactos[nombre])
        else:
            print("contacto no encontrado")
    def editar_contacto(self):
        nombre = input("ingrese el nombre del contacto: ")
        if nombre in self.Contactos:
            nombre_nuevo = input("ingrese el nuevo nombre del contacto: ")
            telefono = input("ingrese el nuevo teléfono del contacto: ")
            gmail = input("ingrese el nuevo gmail del contacto: ")
            self.Contactos[nombre] = {"telefono": telefono, "gmail": gmail}
            self.Contactos[nombre_nuevo] = self.Contactos.pop(nombre)
            print("contacto actualizado: ", self.Contactos[nombre_nuevo])
        else:
            print("contacto no encontrado")
    def cerrar_agenda(self):
        self.bucle = False
        print("agenda cerrada")
    def menu(self):
        while self.bucle:
            print("1 añadir contacto")
            print("2 lista de contactos")
            print("3 buscar contacto")
            print("4 editar contacto")
            print("5 cerrar agenda")
            opcion = input("Seleccione una opción: ")
            if opcion == "1": self.agregar_contacto()
            elif opcion == "2": self.mostrar_contactos()
            elif opcion == "3": self.buscar_contacto()
            elif opcion == "4": self.editar_contacto()
            elif opcion == "5": self.cerrar_agenda()
            else: print("wacho nada que ve lo que pusite")
age = Agenda()
age.menu()