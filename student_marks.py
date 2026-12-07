
name = input("Enter student name: ")

m1 = int(input("Enter marks in English: "))
m2 = int(input("Enter marks in Maths: "))
m3 = int(input("Enter marks in Science: "))
m4 = int(input("Enter marks in Computer: "))
m5 = int(input("Enter marks in Hindi: "))

total = m1 + m2 + m3 + m4 + m5
percentage = total / 5

print("Student Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage)

if percentage >= 90:
    print("Grade: A")
elif percentage >= 75:
    print("Grade: B")
elif percentage >= 60:
    print("Grade: C")
elif percentage >= 40:
    print("Grade: D")
else:
    print("Grade: Fail")
