#-------------------------------
#arithmetic operation on string
#-------------------------------

#concatenation of string
a = "kathmandu"
b = "University"
print(a + " " + b) #output kathmandu University 

#muntiplaction
a = "kathmandu"
print(a * 3) #output kathmandukathmandukathmanduon

#------------------------
#relational opeation
#------------------------

a = "kathmandu"
b = "University"
print(a == b) #output False
print(a != b) #output True
print(a < b) #output True because it uses ascii value of first character of string
#small letter have higher ascii value than capital letter
print(a > b) #output False

#-----------------
#logical operation
#-----------------
print('hello' and 'world') #output world
print('hello' or 'world') #output hello
print(not 'hello') #output False
print('' and 'world') #output ''
