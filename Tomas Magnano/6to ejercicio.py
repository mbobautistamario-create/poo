class cliente:
    def __init__(self): 
      self.depo=[]
    
    def depositar(self):
        nombre=input("ingrese el nombre del cliente: ")
        cantidad=int(input("añada la cantidad que desee agregar: $"))
        self.depo.append({"nombre":nombre,"cantidad":cantidad})
 
    def extraer(self):
        if len(self.depo) == 0:
            print("No hay clientes registrados.")
        else:
            for i in range(len(self.depo)):
                print(f"{i+1}. {self.depo[i]['nombre']} - Saldo: {self.depo[i]['cantidad']}")
            pos = int(input("Ingrese el número del cliente que desea extraer: ")) - 1  
            if 0 <= pos < len(self.depo):
                monto = int(input("Cantidad a extraer: "))
                if monto <= self.depo[pos]["cantidad"]:
                    self.depo[pos]["cantidad"] -= monto
                else:
                    print(f"no hay fondos suficientes de {self.depo[pos]["nombre"]}")    
            else:
                print("numero erroneo de cliente")
    
    def mostrar_total(self):
        if len(self.depo)==0:
            print("no hay nada ingresado...")
        else:
            for i in range(len(self.depo)):
                c=self.depo[i]
                print(f"cliente: {c["nombre"]} - saldo: {c["cantidad"]}")    



class banco:
    
    def __init__ (self):
        self.gestion_cliente=cliente()
    
    def operar(self):
        self.gestion_cliente.depositar()
        self.gestion_cliente.extraer()

    def deposito_total(self):
        total_dia=0
        for c in self.gestion_cliente.depo:
            total_dia+=c["cantidad"]
        print(f"el total del banco en el dia es de: ${total_dia}")

le_banco=banco()
op=0

while op !=5:
    print("1. ingresar datos (depositar)")
    print("2. extraer. ")
    print("3. ver clientes. ")
    print("4. total del dia. ")
    print("5. salir. ")
    op=int(input("ingrese una de las opciones: "))

    
    if op==1:
        le_banco.gestion_cliente.depositar()
    
    if op==2:
        le_banco.gestion_cliente.extraer()

    if op==3:
        le_banco.gestion_cliente.mostrar_total()

    if op==4:
        le_banco.deposito_total() 

    if op==5:
        print("fue un gusto acompañarlo hasta aqui le deseo un buen dia,tarde u noche adios...")
