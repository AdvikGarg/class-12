string=input('Enter any word: ')
char=input('Enter any character: ')

i=0
count=0

while (i<len(string)):
    if string[i]==char:
        count=count+1
    i=i+1
    
print('The number of character in the word is: ',count)    

        