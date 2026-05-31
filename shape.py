class Shape():
    def __init__(self,color):
        self.color=color
    
    def describe(self):
        print("the color is ",self.color)
    
    def area():
        pass
    
class Circle(Shape):
    def __init__(self,color,radius):
        super().__init__(color)
        self.radius=radius
    
    def area(self):
        a=3.14*self.radius*self.radius
        print("area of circle:",a)

x=Circle("pink",7)
x.describe()
x.area()