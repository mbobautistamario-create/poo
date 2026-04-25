class calculadora:
    def __init__(self):
        self.er_num=int(input("ingrese un numero: "))
        self.seg_num=int(input("ingrese otro numero: "))
    
    def suma(self):
        sumador=self.er_num+self.seg_num
        print("la suma dio:",sumador)
    
    def resta(self):
        if self.er_num > self.seg_num: 
            resta=self.er_num-self.seg_num
        if self.er_num < self.seg_num:
            resta=self.seg_num-self.er_num
        if self.er_num == self.seg_num:
            resta=self.seg_num-self.er_num    
        print("la resta dio:",resta)
    
    def division(self):
        if self.er_num < self.seg_num:
            division=self.seg_num/self.er_num
        if self.er_num > self.seg_num: 
            division=self.er_num/self.seg_num
        if self.er_num == self.seg_num:
            division=self.er_num/self.seg_num
        print("la division dio:",division)
    
    def multipli(self):
        multi=self.er_num*self.seg_num
        print("la multiplicacion dio:",multi)                
matigay=calculadora()
matigay.suma()
matigay.resta()
matigay.division()
matigay.multipli()        