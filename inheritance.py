'''#INHERITANCE
#SINGLE INHERITANCE
class animal:
    def sound(self):
        print("animal sound")

class dog(animal):
    def bark(self):
        print("bark")
d=dog()
d.sound()
d.bark()  '''

#MULTIPLE INHERITANCE
class a:
    def methoda(self):
        print('method a')
class b:
    def methodb(self):
        print('method a')
class c(b,a):
    def methodd(self):
        print('method d')
c=c()
c.methoda()
c.methodb()
c.methodd() 

'''#MULTILEVEL INHERITANCE
class A:
    def methodA(self):
        print("A")
class B(A):
    def methodB(self):
        print("B")
class C(B):
    def methodC(self):
        print("C")
c=C()
c.methodA()
c.methodB()
c.methodC()  

#HIERARCHICAL INHERITANCE
class parent:
    def show(self):
        print('parent')
class child1(parent):
    def display(self):
        print('child1')
class child2(parent):
    def got(self):
        print('child2')

c1=child1()
c2=child2()
c1.show()
c1.display()
c2.got()   

#HYBRIDE INHERITANCE
class A:
    def methodA(self):
        print('A')
class B(A):
    def methodB(self):
        print('B')        
class C:
    def methodC(self):
        print('C')
class D(B,C):
    def methodD(self):
        print('D')
d=D()
d.methodA()
d.methodB()
d.methodC()
d.methodD()  '''











