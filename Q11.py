#11.Write a Python program to unzip a list of tuples into individual lists.
list1=[(1,'a'),(2,'b'),(3,'c')]
list2,list3=zip(*list1)
list2=list(list2)
list3=list(list3)
print(list2)
print(list3)

#
x=[(5,'t'),(6,'y'),(9,'e')]
list7,list6=zip(*x)
list7=list(list7)
list6=list(list6)
print(list7)
print(list6)

#other way
a=[(5,'u'),(6,'o'),(9,'f')]
list4=[]
list5=[]
for i,j in a:
    list4.append(i)
    list5.append(j)
print(list4)
print(list5)
#using list comphrensive
list11=[i for i,j in a]
list12=[j for i,j in a]
print(list11)
print(list12)