class agenda:
    def __init__(self):
        self.contact = []
    
    def cont(self):
        nombre = input("Ingrese un nombre: ")
        fono = int(input("Ingrese un numero: "))
        email = input("Ingrese su email: ")
        self.contact.append({"nombre": nombre, "fono": fono, "email": email})

    def lista(self):
        if len(self.contact) == 0:
            print("La agenda no tiene nada")
        else:
            for i in range(len(self.contact)):
                p = self.contact[i]
                
                print(f"{i+1}. {p['nombre']} - tel: {p['fono']} - email: {p['email']}")    
   
    def busca(self):
        buscar = input("Ingrese el nombre que desea buscar: ")
        encontrado = False
        for p in self.contact:
            if buscar.lower() in p["nombre"].lower():
                print(f"Nombre: {p['nombre']} - tel: {p['fono']} - email: {p['email']}")
                encontrado = True
        if not encontrado:
            print("No se encontró ese nombre en la agenda")
                    
    def edit(self):
        self.lista()
        if len(self.contact) > 0:
            pos = int(input("Ingrese el número del contacto que desee editar: ")) - 1
            if 0 <= pos < len(self.contact):
                print("Introduzca los nuevos datos (dejar en blanco los que no desee cambiar)")
                
                
                new_name = input(f"Nombre actual🤙 ({self.contact[pos]['nombre']}): ")
                new_fon = input(f"Número actual🤙 ({self.contact[pos]['fono']}): ")
                new_email = input(f"Email actual🤙 ({self.contact[pos]['email']}): ")
                
                # Estas actualizaciones ahora están bien indentadas
                if new_name: self.contact[pos]['nombre'] = new_name
                if new_fon: self.contact[pos]['fono'] = int(new_fon)
                if new_email: self.contact[pos]['email'] = new_email
                print("Contacto actualizado.")
            else:
                print("Número de contacto inválido.")


op = 0
agende = agenda()
while op != 5:
    print("1. Añadir contacto")
    print("2. Lista de contactos")
    print("3. Buscar contacto")
    print("4. Editar contacto")
    print("5. Cerrar agenda")
        
    op = int(input("Ingrese el número de una de las opciones: "))
    if op == 1:
       agende.cont()
    elif op == 2:
     agende.lista()
    elif op == 3:
       agende.busca()
    elif op == 4:
        agende.edit()
    elif op == 5:
        print("Cerrando programaaaaaaa...")
    else:
        print("Opción incorrecta, pruebe de nuevo.")

