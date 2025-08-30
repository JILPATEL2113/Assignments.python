# 1. Write a python program to sum of the first n positive integers
n=int(input("enter positive integer:"))
if n>=1:
    x=n*(n+1)//2
    print("your positive integer:",x)
else:
    print(" pls enter positive integer")