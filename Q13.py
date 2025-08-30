#13.Write a Python program to sort a dictionary (ascending /descending) by value
a={'a':3,'b':4,'c':2,'d':1}
x=sorted(a.values())
print(x)
Y=sorted(a.keys())
print(Y)
z=sorted(a.items(),key=lambda x:x[1])
k=sorted(a.items(),key=lambda x: x[1],reverse=True )
print(z)
print(k)