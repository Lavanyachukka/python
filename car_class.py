class Car:
    def __init__(self,make,model,year):
        self.make=make
        self.model=model
        self.year=year
    def start(self):
        print(f"The {self.year} {self.make} {self.model} is starting")
    def stop(self):
        print(f"The {self.year} {self.make} {self.model} is stopping")

car1=Car('toyato','camprey',2007)
car2=Car('Benz','camprey',2025)
car1.start()
car2.stop()



