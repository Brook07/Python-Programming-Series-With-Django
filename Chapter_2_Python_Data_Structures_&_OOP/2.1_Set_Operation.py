s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8}
print(s1 | s2)
# Union(|)
# Intersection(&)
print(s1 & s2)
# Difference(-)
print(s1 - s2)      
print(s2 - s1) 
# Symmetric Difference(^)
print(s1 ^ s2)
# Membership Test
print(1 not in s1)
# Iteration
for i in s1:
  print(i)


#-------------------------------------------
#-------------Set Operations----------------
#-------------------------------------------

# len/sum/min/max/sorted
s = {3,1,4,5,2,7}
len(s)
sum(s)
min(s)
max(s)
sorted(s,reverse=True)


# union/update
s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8}

# s1 | s2
s1.union(s1)

s1.update(s2)
print(s1)
print(s2)


# intersection/intersection_update
s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8}

s1.intersection(s2)

s1.intersection_update(s2)
print(s1)
print(s2)



# difference/difference_update
s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8}

s1.difference(s2)

s1.difference_update(s2)
print(s1)
print(s2)


# symmetric_difference/symmetric_difference_update
s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8}

s1.symmetric_difference(s2)

s1.symmetric_difference_update(s2)
print(s1)
print(s2)


# isdisjoint/issubset/issuperset
s1 = {1,2,3,4}
s2 = {7,8,5,6}

s1.isdisjoint(s2)\


s1 = {1,2,3,4,5}
s2 = {3,4,5}

s1.issuperset(s2)

# copy
s1 = {1,2,3}
s2 = s1.copy()

print(s1)
print(s2)