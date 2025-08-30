#Program to find Greatest Common Divisor of two numbers. For example, theGCD of 20 and 28 is 4 and the GCD of 98 and 56 is 14
x=int(input("enter first number:"))
y=int(input("enter second number:"))
while y!=0:
    x,y=y,x%y
print("gcd is:",x)
