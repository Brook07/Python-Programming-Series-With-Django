'''# Loop in string
for i in "Hello, World!":
    print(i) #print each character of string in new line

for i in "World!":
    print("hi") #print hi 6 times because length of string is 6

for i in "Dhulikhel":
    print(i) #print each character of string in new line

#common functions in string
#len,max,min,sorted

a = "kathmandu"
print(len(a)) #output 9
print(max(a)) #output t looks for ascii value of each character and return the character with highest ascii value
print(min(a)) #output a looks for ascii value of each character and return the character with lowest ascii value
print(sorted(a)) #output ['a', 'a', 'd', 'h', 'k', 'm', 'n', 't', 'u'] sorted in ascending order
print(sorted(a,reverse=True)) #output ['u', 't', 'n', 'm', 'k', 'h', 'd', 'a', 'a'] sorted in descending order

#capitalize/ title /Upper /Lower / Swapcase
a = "kathmandu university"
print(a.capitalize()) #output Kathmandu university first character of string is capitalized
print(a.title()) #output Kathmandu University first character of each word is capitalized   
print(a.upper()) #output KATHMANDU UNIVERSITY all characters of string are capitalized
print(a.lower()) #output kathmandu university all characters of string are converted to lowercase
print(a.swapcase()) #output KATHMANDU UNIVERSITY first character of each word is swapped from uppercase to lowercase and vice versa 


#find / index / count
s = "nepal is a beautiful country"
print(s.find("b"))  #output 11 both find and index return the index of first occurrence of the character in string
print(s.index("i")) #output 12 both find and index return the index of first occurrence of the character in string
print(s.count("a")) #output 4 count return the number of occurrence of the character


#startswith / endswith
p = "kathmandu university"
print(p.startswith("k")) #output True checks whether the string starts with the given character or not
print(p.endswith("t")) #output True checks whether the string ends with the given character or


#isalnum / isalpha / isdigit / islower / isupper

'niti1234'.isalnum() #output True checks whether the string contains only alphanumeric characters or not
'niti'.isalpha() #output True checks whether the string contains only alphabetic characters or not
'1234'.isdigit() #output True checks whether the string contains only digits or not
"first_name".isidentifier() #output True checks whether the string is a valid identifier or not


#Split/Join
print("hi my name is nitish".split()) #output ['hi', 'my', 'name', 'is', 'nitish'] split the string into list of words 

print(" ".join(['hi', 'my', 'name', 'is', 'nitish'])) #output hi my name is nitish join the list of words into a single string with space as separator 

#Replace
print('hi my name is utsav'.replace("utsav", "utsab")) #replace the first occurrence of the substring "utsav" with "utsab" in the string

#strip / lstrip / rstrip
print("   hi my name        is utsav   ".strip()) #output hi my name is utsav removes the leading and trailing whitespace from the string
print("   hi my name is utsav   ".lstrip()) #output hi my name is utsav removes the leading whitespace from the string
print("   hi my name is utsav   ".rstrip()) #output   hi my name is utsav removes the trailing whitespace from the string

#length of the sting without using len function
y1 = "today is a beautiful day"
count = 0
for i in y1:
    count += 1
print("length of the sting is : " + str(count))#24 length of the string is printed in each iteration

#cliping the name from email address
email = input("Enter your email address: ")

pos = email.index('@')
print("The name from the email address is: " + email[:pos])


#searching the frequency of a character in a string
u8 = "today is the final of Nepal's Got Talent"
char = input("Enter a character to search for: ")
count = 0

for i in u8:
    if i == char:
        count += 1

print(count)

#removing the letter form the sting


name = "utsav adhikari"
letter = input("Enter a letter to remove from the string: ")
new_name = ""

for i in name:
    if i != letter:
        new_name = new_name + i

print(new_name)


#program to add the invididal word form the sting into a list
sentence = "This is a sample sentence"
words = []
temp_word = ""
for i in sentence:
    if i != " ":
        temp_word += i
    else:
        words.append(temp_word)
        temp_word = ""

words.append(temp_word) #append the last word to the list
print(words) #output ['This', 'is', 'a', 'sample', 'sentence'] list of words in the string     
'''

#write a program to convert the stirng to title case without using title() function 
s9 = input("Enter the string:")
List = []

for i in s9.split():
    List.append(i[0].upper() + i[1:].lower())

print(" ".join(List))
