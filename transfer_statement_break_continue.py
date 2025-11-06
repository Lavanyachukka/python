#break STATEMENT
for i in range(10):
    if(i==7):
        print("process is enough")
        break
    print(i)
print("\n")
#EXAMPLE
x=[10,60,50,30,500,400,650]
for n in x:
    if(n>=500):
        print("thank you")
        break
    print(n)
print("\n")
#write a program if student is pass or fail in 5 subjects
x=[44,43,39,50,48]
for n in x:
    if(n<=40):
        print("student is fail")
        break
print("\n")

#continue STATEMENT
for i in range(10):
    if(i%2==0):
        continue
    print(i)
print("\n")
#EXAMPLE
x=[20,22,3,0,32]
for n in x:
    if(n==0):
        print("zero is not divide-- just skipping")
        continue
    print("100/{}={}",format(n),100/n)
print("\n")
a=10
print(type(a))
