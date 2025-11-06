#if statementram
print("Example for (if)")
name=input("enter name:")
if name=="ram":
    print("Hello ram")
print("How are you")
print("\n")
#if-else statement
print("Example for (if-else)")
name=input("enter name:")
if name=="krishna":
    print("Hello krishna")
else:
    print("Hello guest")
    print("How are you")
print("\n")
#if-elif-else statement
print("Example for (if-elif-else)")
a=int(input("enter a:"))
b=int(input("enter b:"))
c=int(input("enter c:"))
if a>b and b>c:
    print(a)
elif b>a and b>c:
    print(b)
else:
    print(c)
#example
a=int(input("enter a:"))
if a==0:
    print("zero")
elif a==1:
    print("one")
elif a==2:
    print("two")
elif a==3:
    print("three")
elif a==4:
    print("four")
elif a==5:
    print("five")
elif a==6:
    print("six")
elif a==7:
    print("seven")
elif a==8:
    print("eight")
elif a==5:
    print("nine")
else:
    print("a is greater than 5")
