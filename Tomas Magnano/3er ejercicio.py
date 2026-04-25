class triangulo:
    def __init__(self):
        self.pri_lado=int(input("ingrese el primer lado del triangulo: "))
        self.seg_lado=int(input("ingrese el segundo lado del triangulo: "))
        self.terce_lado=int(input("ingrese el tercer lado del triangulo: "))
    def mostrar(self):
        if  self.pri_lado > self.seg_lado and self.pri_lado > self.terce_lado or self.terce_lado > self.pri_lado  and self.terce_lado > self.seg_lado or self.seg_lado > self.pri_lado and self.seg_lado > self.terce_lado:
            print("es un triangulo escaleno 😊")
        if   self.pri_lado > self.seg_lado and self.pri_lado== self.terce_lado or self.pri_lado > self.terce_lado and self.pri_lado== self.seg_lado or self.seg_lado >self.pri_lado and self.seg_lado==self.terce_lado or self.seg_lado > self.terce_lado  and self.seg_lado==self.pri_lado or self.terce_lado > self.pri_lado and self.terce_lado==self.seg_lado or self.terce_lado>self.seg_lado and self.terce_lado==self.pri_lado:
            print("es un triangulo con issoseles 🤳")
        if self.terce_lado== self.pri_lado and self.terce_lado==self.seg_lado:
            print("se un triangulo esquilatero 🎂") 
hola=triangulo()
hola.mostrar()                    