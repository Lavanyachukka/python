'''kilogram=float(input("enter kilograms:"))
pounds=2.2*kilogram
print(f"{kilogram}kilograms is equal to {pounds}pounds")'''

'''for i in range(8,90,3):
    print(i,end=",")  '''

'''string="welcome to python"
characters=list(string)
print(characters) '''

'''elements=eval(input("enter list"))
maximum=max(elements)
print("the largest number from list is :",maximum)  '''

'''def fib(n):
    if(n<=0):
        return invalid
    elif n==1 or n==2:
        return (n-1)
    else:
        a,b=0,1
        for i in range(n-2):
            a,b=b,a+b
        return b
n=int(input("enter the position (n) to find nyh fibonaccai number:"))
print(f"{n}th fibonacci number is:",fib(n)) '''

'''class car:
    def __init__(self,make,model,year):
        self.make=make;
        self.model=model;
        self.year=year;
    def start(self):
        print(f"the{self.year}{self.make}{self.model} is started")
    def stop(self):
        print(f"the{self.year}{self.make}{self.model}is stoping")
car1=car("toyato","camry",2022)
car2=car("toyato","camry",2032)
car1.start()
car2.stop() '''

'''class animal:
    def __init__(self,name):
        self.name=name
    def eating(self):
        print(f"{self.name} is eating")
class dog(animal):
    def bark(self):
        print(f"{self.name}is barking")
class cat(animal):
    def meow(self):
        print(f"{self.name} is meowing")
Dog=dog("husky")
Cat=cat("buddy")
Dog.eating()
Dog.bark()
Cat.eating()
Cat.meow() '''

'''class animal:
    def make_sound(self):
        print("some generic sounds")
class dog(animal):
    def make_sound(self):
        print("woof!")
class cat(animal):
    def make_sound(self):
        print("meow!")
class bird(animal):
    def make_sound(self):
        print("tweet!")
animals=[dog(),cat(),bird()]
for animal in animals:
    animal.make_sound() '''

'''numerator = int(input("Enter numerator: "))
denominator = int(input("Enter denominator: "))
try:
    result = numerator / denominator
    print(f"Result: {result}")
except ZeroDivisionError:
    print("error:cannot divided by zero") '''



        

































