#9. Write a Python program to find the second smallest number in a list.
list=[12,22,34,55,21,55,44]
ok=sorted(set(list))
if len(ok)<2:
    print("np second we want ")
else:
    print(ok[1])
    
#another way
num=[12,13,14,15,11,10]
first=float('inf')
second=float('inf')
for x in num:
    if x< first:
        second= first
        first = x
    elif first<x<second:
        second=x
if second==float('inf'):
    print("need atleast2distinct num")
else:
    print(second)
    