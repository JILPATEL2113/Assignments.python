#16.Counting the frequencies in a list using a dictionary in Python. Input : [1, 1, 1, 5, 5, 3, 1, 3, 3, 1,4, 4, 4, 2, 2, 2, 2]
#Expected output : 1 : 5 , 2 : 4 , 3 : 3 , 4 : 3 , 5 : 2

d=[1,1,1,5,5,3,1,3,3,1,4,4,4,2,2,2,2]
fre={}
for i in d:
    fre[i]=fre.get(i,0)+1
print(fre)