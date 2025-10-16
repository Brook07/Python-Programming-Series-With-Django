# Immutable types (can’t be changed)
x = 10
print(id(x))  # memory address before change

x = x + 5
print(id(x))  # memory address after change


# Mutable type (can be changed)
my_list = [1, 2, 3]
print(id(my_list))  # before

my_list.append(4)
print(id(my_list))  # after

