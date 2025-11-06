'''numerator = int(input("Enter numerator: "))
denominator = int(input("Enter denominator: "))
result = numerator / denominator
print(f"Result: {result}") 

class Animal: 
    def make_sound(self): 
        print("Some generic animal sound.") 
class Dog(Animal): 
    def make_sound(self): 
        print("Woof!") 
class Cat(Animal): 
    def make_sound(self): 
        print("Meow!") 
class Bird(Animal): 
    def make_sound(self):
        print("Tweet!")
# Polymorphic behavior 
animals = [Dog(), Cat(), Bird()]
for animal in animals:
    animal.make_sound() 

class Animal: 
    def __init__(self, name): 
        self.name = name 
    def eat(self): 
        print(f"{self.name} is eating.") 
class Dog(Animal): 
    def bark(self): 
        print(f"{self.name} is barking.") 
class Cat(Animal): 
    def meow(self): 
        print(f"{self.name} is meowing.") 
# Example usage 
dog = Dog("Buddy") 
cat = Cat("Whiskers")
dog.eat() 
dog.bark()  
cat.eat() 
cat.meow()


class Car: 
    def __init__(self, make, model, year): 
        self.make = make 
        self.model = model 
        self.year = year 
    def start(self): 
        print(f"The {self.year} {self.make} {self.model} is starting.") 
    def stop(self): 
        print(f"The {self.year} {self.make} {self.model} is stopping.") 
# Example usage 
car1 = Car("Toyota", "Camry", 2022) 
car2=Car("Toyota", "Camry", 2032) 
car1.start() 
car2.stop() 

kilograms = float(input("Enter weight in kilograms: ")) 
pounds = kilograms * 2.2 
print(f"{kilograms} kilograms is equal to {pounds} pounds.") 

for num in range(8, 90, 3):
      print(num, end=', ')
print()  
input_string = "I Love Python"
char_array = list(input_string)
print("Array of characters:", char_array)
numbers = eval(input("Enter list:"))
largest = max(numbers) 
print("The largest number in the list is:", largest) '''
def fibonacci(n): 
    if n <= 0: 
        return "Invalid input" 
    elif n == 1 or n == 2: 
        return n-1 
    else: 
        a, b = 0, 1 
        for _ in range(n - 2): 
            a, b = b, a + b 
        return b 
 
n = int(input("Enter the position (n) to find nth Fibonacci number: ")) 
print(f"The {n}th Fibonacci number is:", fibonacci(n))







