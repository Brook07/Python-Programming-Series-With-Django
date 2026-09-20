#---------------------------------------------------------------------------------------------------------------------
### `*args and **kwargs`
#`*args and **kwargs` are special Python keywords that are used to pass the variable length of arguments to a function
#---------------------------------------------------------------------------------------------------------------------
''' 
def multiply(*kwargs):
    product = 1

    for i in kwargs:
         product = product * i

    print (kwargs)
    return product
    
result = multiply(1,2,3,4,5,6)
print(result)


def display(**salman):
    for key,value in display.items():
        print(key, '->', value)

display(
        india = "delhi",
        nepal = "kathmandu",
        srilanka = "colombo",
        maldives = "male" 
        )


#Append-Adds an element into a list

List = [1,2,3,4,5]
print(List.append(6))
print(List)

'''

