names = []
marks = []

# Taking student details
for i in range(10):
    name = input("Enter student name: ")
    mark = float(input("Enter student marks: "))

    names.append(name)
    marks.append(mark)

# Finding the topper
highest = max(marks)
position = marks.index(highest)

print("\nTopper:", names[position])
print("Highest Marks:", highest)

# Finding the lowest scorer
lowest = min(marks)
position = marks.index(lowest)

print("Lowest Scorer:", names[position])
print("Lowest Marks:", lowest)

# Calculating class average
average = sum(marks) / len(marks)

print("Class Average:", average)

# Counting students above average
count = 0

for mark in marks:
    if mark > average:
        count = count + 1

print("Students Above Average:", count)