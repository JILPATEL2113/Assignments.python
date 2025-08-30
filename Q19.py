#19.Write a Python function that takes a list and returns a new list with unique
#elements of the first list.
list1=[1,2,3,4,3,2,1,4,5,5,6,5,4,8]
unique_list=[]
for i in list1:
    if i not in unique_list:
          unique_list.append(i)
print(unique_list)

#otherway

list2=[1,2,3,4,5,6,4,3,1,6,7]
list_new=set(list2)
print(list(list_new))
