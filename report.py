num_students = int(input("Enter number of students: "))

for i in range(num_students):
    print("\nEnter details for student", i+1)
student_id = input("Enter Student ID: ")
name = input("Enter Name: ")

print(student_id, name)
marks = {}

n = int(input("Enter number of subjects: "))

for i in range(n):
    subject = input("Enter subject name: ")
    score = int(input("Enter marks: "))
    marks[subject] = score

print(marks)
total = sum(marks.values())
average = total / len(marks)

print("Average:", average)
if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "Fail"

print("Grade:", grade)
print("\n------ REPORT CARD ------")
print("ID:", student_id)
print("Name:", name)

for sub, mark in marks.items():
    print(sub, ":", mark)

print("Average:", average)
print("Grade:", grade)