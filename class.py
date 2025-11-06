#class:this is used to impliment encapsulation concept
#class contains data variables(attributes) and member-functions(methods or actions)
#encapsulation:wraping up the data and functions into a single unit
#also used to hiding the data
#without class there is no object

#CLASS:
#syntax:
#class classname:
#   "documenttation string"(optional)
#1)print(classname.__doc__) this is used to print documentation string which is in the class 
#2)help(classname)


'''class student:
    "This is student class with required data"
help(student)
print(student.__doc__)'''

'''class student:
    "class demo on student class"
    def __init__(self): #constructor is define as __init__(self)without parameters
        self.name='ram'
        self.age=20
        self.marks=80
    def talk(self):
        print(student.__doc__)
        print("Hello i am:",self.name)
        print("My age is:",self.age)
        print("My marks are:",self.marks)
s=student() #s is object
s.talk()   '''

'''class student:
    "class demo on student class"
    def __init__(self,name,age,marks): #constructor is define as __init__(list of parameters)with parameters
        self.name=name
        self.age=age
        self.marks=marks
    def talk(self):
        print(student.__doc__)
        print("Hello i am:",self.name)
        print("My age is:",self.age)
        print("My marks are:",self.marks)
name=(input())
age=int(input())          #values given by the keyboard
marks=int(input())
s=student(name,age,marks)
s.talk() '''

'''class tests:
    def __init__(self):
        print("constructor exeuction")
    def m1(self):
        print("method exeuction")
t1=tests()
t2=tests()
t1.m1()

class student:
    def __init__(self,x,y,z):
        self.name=x
        self.age=y
        self.marks=z
    def display(self):
        print("student.name:{}\nage:{}\nmarks:{}".format(self.name,self.age,self.marks))
s1=student('ram',11,32)
s1.display()
s1=student('rani',12,33)
s1.display() '''

'''#INSTANCE VARIABLES(object level variable)
class student:
    def __init__(self,name,rno):
        #1)instance variables created inside constructor using self
        self.name=name
        self.rno=rno
        print("inside constructor")
        print("Name:",self.name)
        print("Rno:",self.rno)
    def update_marks(self,marks):
        #2)instance variable created/modified inside instance method using self
        self.marks=marks
        print("\ninside instance method")
        print("marks:",self.marks)
#creating object of student
s1=student("Anil",101)
#3)Accessing and modifying instance variables from outside the class using object reference
print("\noutside of class:")
print("Name(before):",s1.name)

#modifying instance variable
s1.name="Anil kumar"
print("Name(after):",s1.name)

#calling instance method to add/update marks
s1.update_marks(85)

#Accessing newly added instance variable(marks)from outside
print("Marks(outside):",s1.marks)   '''

'''class employee:
    def __init__(self,name,empid):
        self.name=name
        self.empid=empid
        self.salary=50000
        print("inside constructor")
        print(self.__dict__)
    def remove_salary(self):
        #1)deleting instance variable within class
        del self.salary
        print("\nAfter deleting salary within class:")
        print(self.__dict__)
#creat object
e1=employee("anil",1001)
e2=employee("sam",102)
#2)Deleting instance variable from outside of the class
del e1.empid
del e2.empid
print("\nafter deleting empid from outside the class")
print(e1.__dict__)
print(e2.__dict__)
#call method to delete salary from within the class
e1.remove_salary()
e2.remove_salary()'''


'''#STATIC VARIABLES(class level variables)
class test:
    x=10
    def __init__(self):
        self.y=20
t1=test()
t2=test()
print('t1:',t1.x,t1.y)
print('t2:',t2.x,t2.y)
test.x=888
t1.y=999
print('t1:',t1.x,t1.y)
print('t2:',t2.x,t2.y) '''

class student:
    college_name="Aditya college"
    def __init__(self):
        #1)Accessing/modifying static variable inside constructor
        student.college_name="Aditya engineering college" 


ISTANCE METHODS
class student:
    def __init__(self,name,marks):
        self.name=name;
        self.marks=marks;
    def display(self):
        print('hi',self.name)
        print('your marks are',self.marks)
    def grade(self):
        if self.marks>=60:
            print('you got first grade')
        elif self.marks>=50:
            print('you got second grade')
        elif self.marks>=35:
            print('you got third grade')
        else:
            print('you are failed')
n=int(input('enter number of students'))
for i in range(n):
    name=input('enter name')
    marks=int(input('enter marks'))
    s=student(name,marks)
    s.display()
    s.grade()
    print()   

CLASS METHODS
class test:
    count=0
    def __init__(self):
        test.count=test.count+1
    @classmethod
    def noofobjects(cls):
        print('the number of objects for test class:',cls.count)
t1=test()
t2=test()
test.noofobjects()
t3=test()
t4=test()
t5=test()
test.noofobjects()


#STATIC METHODS
class aditya:
    @staticmethod
    def add(x,y):
        print('the sum values is:',(x+y))

    @staticmethod
    def sub(x,y):
        print('the sum values is:',(x-y))

    @staticmethod
    def avg(x,y):
        print('the sum values is:',(x+y)/2)

aditya.add(10,20)
aditya.sub(40,20)
aditya.avg(10,20)   '''































