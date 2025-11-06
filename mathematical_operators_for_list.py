#Using Mathematical operators for list objects:
#Concatination operator(+)
#we can use + to concatinate 2 lists into a single list
a=[1,2,3,4]
b=[6,7,8,9]
c=a+b
print(c)
c=a+[37]
print(c)

#Repetition Operator(*)
#we can use repetation operator * to repeat elements of list specified number of times
x=[10,20,30]
y=x*3
print(y)

#COMPARING LIST OBEJECTS
x=[1,2,3]
y=[3,6,8]
z=[4,7,6]
print(x==y)
print(x!=z)
print(y==z)
print("\n")
#MEMBERSHIP OPERATIONS
#we can check whether element is a member of the list or not by using membership operators
#in operator
#not in operator
n=[10,20,30,40]
print(10 in n)
print(10 not in n)
print(50 in n)
print(50 not in n)
#clear()
#to remove all elements in the list
n.clear()
print(n)
