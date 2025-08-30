#14.Write a Python program to find the highest 3 values in a dictionary
d={'a':10,'b':11,'c':22,'d':33}
x=sorted(d.values())
if len(x)<3:
    print("too low")
else:
    print(x[1])