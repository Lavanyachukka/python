#SET DATA STRUCTURE
s={10,20,30}
print(type(s))
t={}
print(type(t))

#IMPORTANT FUNCTIONS OF SET
#add(x) :- to add only one element into set
s={10,20,30}
s.add(40)
print(s)

#update(x,y,z) :- to add multiple elements to set
s={10,20,30,40}
i={50,60,70,10}
s.update(i)
print(s)
s.update(i,range(5))
print(s)

#copy() :-returns copy of the set
s={10,20,30}
s1=s.copy()
print(s1)

#pop() :- thus is used to remove and returns some random element from the set
s={10,50,80,120}
print(s)
print(s.pop())
print(s)

#remove(x) :- it removes specified element from the set
              #if the element is not present in the set then give error
s={40,10,30,20}
s.remove(30)
print(s)

#discard(x) :- it removes specified element from the set
              #if the element is not present in the set then  not give error
s={10,20,30}
s.discard(10)
print(s)
s.discard(50)

#clear() :- to remove all elements in the set
s={10,20,30,40}
print(s)
s.clear()
print(s)

#MATHEMATICAL OPERATIONS ON THE SET
#union() :- we can use this function to return all elements present in the both sets
x={10,20,30}
y={20,30,40,50}
print(x.union(y))
print(x|y)

#intersection() :-returns common elements present in both sets
x={10,20,30}
y={20,30,40,50}
print(x.intersection(y))
print(x&y)

#difference()
x={10,20,30,40}
y={30,40,50,60}
print(x.difference(y))
print(y.difference(x))
print(x-y)
print(y-x)

#symmetric_difference():- returns elements present in both x and y but not in in both
x={10,20,30,40}
y={30,40,50,60}
print(x.symmetric_difference(y))
print(x^y)





