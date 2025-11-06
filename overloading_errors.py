'''#overloading:-single thing perform mulitiple tasks
#operator overloading:-
class point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self,other):
        return point(self.x+other.x,self.y+other.y)
    def __str__(self):
        return f'({self.x},{self.y})'
p1=point(2,3)
p2=point(4,5)
#print(p1+p2)
#p3=point(0,0)
p3=p1+p2
print(p3)   

class student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def __eq__(self,other):
        return(self.roll==other.roll and self.name==other.name)
s1=student("ram",11)
s2=student("sam",12)
s3=student("ram",11)
print(s1==s3) #print bool means true (or) false
print(s1==s2)   

#Method overloading:-same name but different parameters
#default parameters:
class demo:
    def greet(self,name=None):
        if name:
            print(f"hello,{name}!")
        else:
            print("hello")
obj=demo()
obj.greet()
obj.greet("anil")   
#variable length:
class calculator:
    def add(self,*args):
        return sum(args)
c=calculator()
print(c.add(2))
print(c.add(2,3))
print(c.add(2,3,4))   

#constructor overloaing:-
#default arguments:
class student:
    def __init__(self,name=None,age=None):
        if name and age:
            print(f"Name:{name},Age:{age}")
        elif name:
            print(f"Name:{name}")
        elif age:
            print(f"Age:{age}")
        else:
            print("No details")
s1=student()
s2=student("ram")
s3=student(12)
s4=student("anil",11)   

#ERRORS
#Exception Handling try-except
try:
    x=int(input("enter value:"))
    print(f"x={x}")   #if give x=ten error:value error
except valueError:
    print("that's not a valid number!please enter an integer.")
    print("program continues after the try-except block.")


try:
    y=10/0 #zero division error
except ZeroDivisionError:
    print("cannot divided by zero")  

#example
try:
    num=int(input("enter a number:"))
    print(10/num)
except ZeroDivisionError:
    print("cannot divide by zero!")
except ValueError:
    print("invalid input")
else:
    print("No exceptions occured!")
finally:
    print("Execution complete.")   '''






