
list=eval(input("enter list:"))
print(list)
print(type(list))
print("\n")

#l=list(range(0,10,2))
#print(l)
#print(type(l))
#print("\n")


#split
s="learning python !!"
l=s.split()
print(l)
print(type(l))

#insert an element into list 
n=[10,20,30,40]
print(n)
n[1]=777
print(n)


#list using slice operator
#syntax=list[start:stop:step]
#start==>it indicates the index where slice
n=[0,1,2,3,4,5,6,7,8,9,10]
print(n[1:10:1])
print(n[2:7:2])
print(n[4:100])
print(n[3:7])


#list using while loop
n=[0,1,2,3,4,5,6,7,8,9,10]
i=0
while i<len(n):
    print(n[i])
    i=i+1




















