#IMPORTANT FUNCTIONS OF LIST
#1)To get information about list
#len(), count(), index()

#len()
#calculate number of elements i the list
n=[1,2,3,4,5]
print(len(n))

#count()
#calculate number of times repeated a specific element
n=[1,2,2,2,2,3,4,5]
print(n.count(2))

#index()
#calculate
n=[1,2,3,4,5,6]
print(n.index(4))
if 7 in n:
    print(n.index(7))
else:
    print("7 is not in this list")


#
#append(),insert(),extend()

#append()
#append function is used to add the element into the list
list=[]
list.append(1)
list.append(2)
list.append(3)
list.append(4)
print(list)

#insert()
#to insert item at specific index position
n=[6,2,3,4,5]
n.insert(1,888)
n.insert(10,999)
n.insert(-12,222)
n.insert(-1,333)
print(n)

#extend()
#to add all items of one list to another list
#l1.extend(l2)--all items present in l2 will be added to l1
order1=[1,2,3,4]
order2=[6,7,8,9]
order1.extend(order2)
print(order1)
#example
order=["chicken","mutton","fish"]
order.extend("mushroom")
print(order)

#remove()
#we can use this function to remove specified item from the list.
n=[10,20,30]
n.remove(10)
print(n)

#pop()
#it removes and returns the last element of the list
n=[10,20,30,40]
print(n.pop())
print(n.pop())
n.pop(0)
print(n)
#n=[]
#print(n.pop())

#reverse()
#we can use to reverse() order of elements of list
n=[10,20,30,40]
n.reverse()
print(n)

#sort()
n=[20,5,15,10,0]
n.sort(reverse=True)#descending order
print(n)
n.sort()
print(n)
s=["Dog","Banana","Cat","Apple"]
s.sort()
print(s)
#x=[20,10,"a","b"]
#x.sort()
#print(x)


















