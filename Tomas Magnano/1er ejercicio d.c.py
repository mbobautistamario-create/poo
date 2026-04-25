class alumno:
    def __init__(self):
        self.nombre=input("ingrese el nombre del chiquillo: ")
        self.nota=float(input("la nota del nene: "))
    
    def mostrar(self):
        if self.nota >6:
            print("aprobo")
        else:
            print("no aprobaste rey")    
            
        print("el nombre es: ",self.nombre)
        print("la nota es: ",self.nota)

otario=alumno()
otario.mostrar()
            