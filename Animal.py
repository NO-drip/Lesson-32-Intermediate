from abc import ABC, abstractmethod

class Animal(ABC):
    def type (self):
        pass

class Human(Animal):
    def type(self):
        print("I can walk.")

class Bug(Animal):
    def type(self):
        print("I can crawl.")

class Horse(Animal):
    def type(self):
        print("I can gallop.")

class Dolphin(Animal):
    def type(self):
        print("I can swim in the ocean.")

x = Human()
x.type()

b = Bug()
b.type()

a = Horse()
a.type()

d = Dolphin()
d.type()