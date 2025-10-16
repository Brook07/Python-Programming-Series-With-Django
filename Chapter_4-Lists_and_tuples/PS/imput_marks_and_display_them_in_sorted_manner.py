marks = []

print("Enter the marks of six students :")

for i in range(6):
    mark = float(input(f"{i+1} ."))
    marks.append(mark)

sorted_marks = marks.sort()
print(marks)
