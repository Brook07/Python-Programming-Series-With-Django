# Write a program to fill a letter template given below with name and date.
''' letter =
        Dear <|Name|>
        You are selected!
        <|Date|>
'''

# Template for the letter
letter = '''
Dear <|Name|>
You are selected!
<|Date|>'''

# Taking input from the user
name = input("Enter the name : ")
date = input("Enter the date : ")

# # Replacing placeholders with actual values
letter =   letter.replace("<|Name|>",name)
letter = letter.replace("<|Date|>",date)

print("\n")
print(letter)