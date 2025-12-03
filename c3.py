from abc import ABC, abstractmethod

# abstract class
class Animal(ABC):
    def move(self):
        pass

    # sub classes
class Human(Animal):

        def move(self):
            print("I can walk and run")

class snack(Animal):

     def move(self):
          print("I can crawl")

class Dog(Animal):

     def move(self):
          print("I can bark")

class Lion(Animal):

     def move(self):
          print("I can roar")

# Driver code
R = Human()
R.move()

K = snack()
K.move()

R = Dog()
R.move()

K = Lion()
K.move()
