#3. Write a Python program to count the occurrences of each word in a given sentences
sentence=input('enter name:')
words=sentence.lower().split()  #convert all letter into small letter ND BREAK THE SENTENCES INTO LIST OF WORDS
word_count={}  #make an impty dictionary  it will store each word with how many times it occurs
for word in words:
    word_count[word]=word_count.get(word,0)+1
print(word_count)


x=input("enter name;")
y=x.lower().split()
word_count={}
for word in y:
    word_count[word]=word_count.get(word,0)+1
    
print(word_count)