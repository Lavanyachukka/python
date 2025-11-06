#Write a Python program that demonstrates inheritance by crea ng a base class Animal and 
#derived classes like Dog, Cat, etc., each with their specific behaviors.
class animal:
    def __init__(self,name):
        self.name=name
    def eat(self):
        print(f"{self.name} is eating")
class Dog(animal):
        def bark(self):
            print(f"{self.name} is barking")
class Cat(animal):
        def meow(self):
            print(f"{self.name} is meowing")

dog=Dog("puppy")
cat=Cat("buddy")
dog.eat()
dog.bark()
cat.eat()
cat.meow()
