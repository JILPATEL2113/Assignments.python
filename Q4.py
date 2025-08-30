#4. Write a Python program to get a single string from two given strings, separatedbya space and swap the first two characters of each string
x=input("enter first name:")
y=input("enter second name:")
new_x=y[:2] + x[2:]
new_y=x[:2] + y[2:]
result=new_x+"-"+new_y
print("result:",result)