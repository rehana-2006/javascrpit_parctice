class Calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    
    def add(self):
        c=self.a + self.b
        print("sum of a and b is ",c)
    
    def subtract(self):
        c=self.a - self.b
        print("subtract of a and b is ",c)

    def multiply(self):
        c=self.a * self.b
        print("multiply of a and b is ",c)

    def divide(self):
        try:
            c=self.a/self.b
            print("division of and b is",c)
        except ZeroDivisionError:
            print("there is error")
    
num=Calculator(20,0)
num.add()
num.subtract()
num.multiply()
num.divide()
