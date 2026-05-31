class Person():
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def show(self):
        print("name:",self.name)
        print("age:",self.age)

class Student(Person):
    def __init__(self,name,age):
        super().__init__(name,age)
    
x=Student("rehana",19)
x.show()