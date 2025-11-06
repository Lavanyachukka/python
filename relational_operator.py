#relational operator exists boolean datatype only (True or False)
a=10
b=3
print(a,'>',b,'=',a>b)  #cancortinate
print('a<b=',a<b)
print('a>=b=',a>=b)
print('a<=b=',a<=b)
print('a==b=',a==b)
print('a!=b=',a!=b)
c="good"
d="morning"
print('\nc<d=',c<d)
print(c+'>'+d+'=',c>d)  #cancotinate
print('c<=d=',c<=d)
print('c>=d=',c>=d)
print('c==d=',c==d)
print('c!=d=',c!=d)
print('\n')
print(True>True)   #True=1,False=0
print(True<True)
print(True==True)
print(10<True)
print(0>=False)


#example; program for printing rollnumber and name from keyboard
rollnumber=input("rollnumber=")
name=input("name=")
print("my rollnumber is:",rollnumber,"\nmy name is:",name)
length=len(name) #length of the name(number of letters in the name)
print("number of letters in the above name:",length)

