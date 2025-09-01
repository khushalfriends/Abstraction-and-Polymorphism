from abc import ABC, abstractmethod

class absclass(ABC):
    def print(self,x):
        print("The value is", x)

    @abstractmethod
    def task(self):
        print("We are inside Absclass task")


class child_class(absclass):
    def task(self):
        print("We are inside Absclass task")

ob1 = child_class()
ob1.task()
ob1.print(100)
        
