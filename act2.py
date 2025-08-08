from abc import ABC,abstractmethod
#creating base class

class animal(ABC):
    def move(self):
        pass


#sub class is

class human(animal):
    def move(self):
        print("I can walk and run")
class snake(animal):
    def move(self):
        print("i can crawl")
class dog(animal):
    def move(self): 
        print("i can BARK")
class lion(animal):
    def move(self):
        print("i can roar")


#creating objects

ob1=human()
ob1.move()
ob2=snake()
ob2.move()
ob3=dog()
ob3.move()
ob4=lion()
ob4.move()