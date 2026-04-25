class padre:
    
    def __init__(self,titular,cantidad):
        self.titular=titular
        self.cantidad=cantidad
    
    def printdatos(self):
        print(f"titular: {self.titular}")
        print(f"cantidad: {self.cantidad}")

class caja(padre):
    def __init__(self,titular,cantidad):
        super().__init__(titular,cantidad)

    def mostrar_infor(self):
        self.printdatos()

class plazofijo(padre):
    
    def __init__(self, titular, cantidad, plazo, interes):
        super().__init__(titular,cantidad)
        self.plazo=plazo
        self.interes=interes

    def importe_interes(self):
        return self.cantidad * self.interes / 100
        
    def mostrar_info(self):
        self.printdatos()
        print(f"el plazo es de: {self.plazo} dias")
        print(f"el interes es del: {self.interes}%")
        print(f"el total que se va a cobrar del interes es: ${self.importe_interes()}")


ahorro=caja("eduardo",50000)
ahorro.mostrar_infor()   

plazo=plazofijo("tomas",100000,30,0.75)
plazo.mostrar_info()