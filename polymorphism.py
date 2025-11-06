class Animal:
    def make_sound(self):
        print("Some generic sounds")
class Dog(Animal):
    def make_sound(self):
        print("Dog is barking")
class Cat(Animal):
    def make_sound(self):
        print("Cat is meowing")
class Bird(Animal):
    def make_sound(self):
        print("Birds is chirping")

animals=[Dog(),Cat(),Bird()]
for animal in animals:
    animal.make_sound()
