#8. Write a Python program to check whether a list contains a sublist.
list1=[1,2,3,4,5,6]
sub_list=[3,4]
found = False
for i in range(len(list1)-len(sub_list)+1):
    if list1[i:i+len(sub_list)]==sub_list:
        found= True
        break
print(found)   

