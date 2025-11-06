#Write a Python program that defines a Car class with a ributes like make, 
#model, and year, and methods like start() to start the car and stop() to stop it.
class car:
    def __init__(self,make,model,year):
        self.make=make
        self.model=model
        self.year=year
    def start(self):
        print(f"The {self.year} {self.make} {self.model} is starting.")
    def stop(self):
        print(f"The {self.year} {self.make} {self.model} is stopping.")

c1=car("toyota","camry",2022)
c2=car("toyota","camry",2032)
c1.start()
c2.stop()
        
