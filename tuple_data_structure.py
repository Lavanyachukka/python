#TUPLE DATA STRUCTURE
t=10,20,30,40
print(t)
print(type(t))
a=10,
print(a)
print(type(a))
a=20
print(a)
print(type(a))
t=()
print(t)
print(type(t))
print()

#Accessing elements of tuples
#by using index
t=(10,20,30,40,50,60)
print(t[0])
print(t[-1])
#print(t[100])

#by using slice operator
t=(10,20,30,40,50,60)
print(t[2:5])
print(t[2:100])
print(t[::2])
print(t[::3])

#mathematical operators for tuple
#1)concatination operator(+)
t1=(10,20,30)
t2=(40,50,60)
t3=t1+t2
print(t3)
#multiplication operator or repetition operator(*)
t1=(10,20,30)
t2=t1*3
print(t2)

#IMPORTANT FUNCTIONS OF TUPLE
#len()
t=(10,20,30,40)
print(len(t))
#count()
t=(10,20,30,20)
print(t.count(20))
#index()
t=(10,20,30,40)
print(t.index(40))
#sorted()
t=(40,10,30,20)
t1=sorted(t)
print(t1)
print(type(t1))
print(t)
t2=sorted(t,reverse=True)
print(t2)
#max(),min()
print(max(t))
print(min(t))























