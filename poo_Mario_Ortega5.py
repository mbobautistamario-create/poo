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
         self.contactos = []
         self.nombre = []
         self.telefono = []
         self.email = []
    def agregar_contacto(self):
        nombre = input("Ingrese el nombre del contacto: ")
        telefono = input("Ingrese el teléfono del contacto: ")
        email = input("Ingrese el email del contacto: ")
        self.contactos.append({"nombre": nombre, "telefono": telefono, "email": email})
        print("Contacto agregado exitosamente.")