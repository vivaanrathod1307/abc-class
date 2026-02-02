from abc import ABC,abstractmethod
class absclass(ABC):
    def print(self,x):
        print( x)
    def task(self):
        print("we are in a abstract class")
class test(absclass):
    def task(self):
        print("we are inside a test class")
obj=test()
obj.print(100)
obj.task()