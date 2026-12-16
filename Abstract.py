from abc import ABC, abstractmethod 

class Absclass(ABC):
    def print(self, x):
        print(f"The passed value is {x}")

    @abstractmethod
    def task(self):
        print("We are inside abstract class")

class testing_class(Absclass):
    def task(self):
        print("We are inside testing class")

obj = testing_class()
obj.task()
obj.print(200)



    