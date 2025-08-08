from abc import ABC,abstractmethod
#create base class
class Absclas(ABC):
    def printing_value(self,x):
        print("the passed value is",x)
    #abstract method
    @abstractmethod
    def task(self):
        print("we are inside the abstract task")


#creating subclass

class testclass(Absclas):
    def task(self):
        print("we are inside the testclass task")

#creating object of testclass

obj=testclass()
obj.task()
obj.printing_value(6)