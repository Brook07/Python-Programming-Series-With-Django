#Integer
print(10)

#9*10^308
print(9e308)

# Decimal/Float
print(9.23)
print(1.7e309) #1.7*10^309

#Booleen
print(True)
print(False)

#String
print("i am learning python")

# complex
print(3+4j)

# List-> C-> Array
print([50,40,30,20,10])

#Tuple-> C-> Array
#tuple can store 
print((50,40,30,20,10))

# Tuple example
t = (50, 40, 30, 20, 10)
print("Tuple:", t)
# t[0] = 100  # ❌ This will raise an error (immutable)

# List example
l = [50, 40, 30, 20, 10]
print("List before change:", l)
l[0] = 100  # ✅ Allowed
print("List after change:", l)


# Sets
print({10,20,30,40,50})

# Dictionary
print({'fname':'Utsav',
       'gender':'Male',
       'weight':76,
       'age':21
       })

#type
print(type([10,20,30]))
print(type((50,40,30,20,10)))
print(type({10,20,30,40,50}))
print(type({'fname':'Utsav', 'gender':'Male', 'weight':76, 'age':21}))