#10.Write a Python program to get unique values from a list
listl=[12,13,43,'jil','kill','kill',12]
list1=set(listl)
print(list1)

#other way
uniue_values=list({i for i in listl})
print(uniue_values)