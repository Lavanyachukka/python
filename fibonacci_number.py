def fibonacci(n):
    if n<=0:
        return "Invalid input"
    elif n==1 or n==2:
        return n-1
    else:
        a,b=0,1
        for _ in range(n-2):
            a,b=b,a+b
        return b

n=int(input("Enter the n value to find the nth fibonacci number:"))
ans=fibonacci(n)
print(f"The fibonacci number at the {n}th position is {ans}")
            
