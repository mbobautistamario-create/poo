class persona:
    def __init__(self):
        self.nombre=input("igrese el nombre de la persona:")
        self.edad=int(input("ingrese la edad de la persona:"))
    
    def mostrar(self):    
        if self.edad > 18:
            print("ya tiene sus telediarios")
        else:
            print("es menor")
        print("se llama:",self.nombre)
        print("tiene:",self.edad)    

juan=persona()
juan.mostrar()
