#Q6. Write a Python program to find the first appearance of the substring 'not' and'poor' from a given string,
# if 'not' follows the 'poor', replace the whole 'not'...'poor' substring with 'good'. Return the resulting string

text=input("enter text:")
new_text=text.find("not")
new_text1=text.find("poor")
if new_text !=-1 and new_text1 > new_text:
    text=text[:new_text]+ "good" +text[new_text1+4:]
print(text)




                        