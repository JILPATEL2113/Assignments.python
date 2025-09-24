#18. Python Program to Find Factorial of Number Using Recursion
def isfact(num):
    if num==1:
        return 1
    else:
        return num*isfact(num-1)
print(isfact(5))