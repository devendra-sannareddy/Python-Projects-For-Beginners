print("STUDENT MARKS CALCULATOR")

name = input("Enter student name: ")

mark1 = float(input("Enter subject 1 marks: "))
mark2 = float(input("Enter subject 2 marks: "))
mark3 = float(input("Enter subject 3 marks: "))
mark4 = float(input("Enter subject 4 Marks: "))

total = mark1 + mark2 + mark3 +mark4
average = total / 4

print("\nStudent Name:", name)
print("Total Marks:", total)
print("Average Marks:", average)

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
elif average >= 40:
    print("Grade: D")
else:
    print("Grade: Fail")
