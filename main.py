class Add():
    def __init__(self,num1,num2,num3):
        self.num1 = num1
        self.num2 = num2
        self.num3 = num3
    def calculate(self):
        ans = self.num1 + self.num2 + self.num3
        print(ans)

triplet1 = Add(1,2,3) 
triplet1.calculate()  
triplet2 = Add(2,4,34)
triplet2.calculate()