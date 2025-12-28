def primeNumber(n):
    if n<=1:
        return"Not a prime Number"
    for i in range(2,n):
        if n%i==0:
            return "Not a prime Number"
    return"prime Number"
n=int(input("Enter a prime Number :")) 
print(primeNumber(n))