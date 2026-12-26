# A My Family Trait Tree program that builds a parent class holding shared family traits, a child class that inherits and adds its own details, overrides a method to show everything together, and checks the family connection with issubclass()
class familytraittree:
    def __init__(self,eyecolour,height):
        self.eyecolour=eyecolour
        self.height=height
    def show(self):
        print(f'hi your eyeclour is: {self.eyecolour} hi your height is: {self.height} ')
class son(familytraittree):
    def __init__(self,name,age,eyecolour,height):
      self.age=age
      self.name=name
      super().__init__(eyecolour,height)
    def show(self):
        print(f'your name is:{self.name} and your age is {self.age}')
        super().show()
b1= son('john',12,'brown',179)    
b1.show()
         




                

    