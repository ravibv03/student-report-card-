print("=== STUDENT REPORT CARD GENERATOR ===")
student = {}   
subjects = []  
marks = []     
student['name'] = input("Enter student name: ")
student['roll'] = input("Enter roll number: ")
while True:
    try:
        n = int(input("Enter number of subjects: "))
        break
    except ValueError:
        print("Invalid input! Enter a number only.")
for i in range(n):
    subject_name = input(f"Enter subject {i+1} name: ")
    subjects.append(subject_name)
    while True:
        try:
            mark = float(input(f"Enter marks for {subject_name}: "))
            break
        except ValueError:
            print("Invalid marks! Please enter a number.")
    
    marks.append(mark)
student['subjects'] = tuple(subjects)
student['marks'] = tuple(marks)
total = sum(marks)
avg = total / n
if avg >= 90:
    grade = "A+"
elif avg >= 75:
    grade = "A"
elif avg >= 60:
    grade = "B"
elif avg >= 45:
    grade = "C"
else:
    grade = "F"
student['total'] = total
student['average'] = avg
student['grade'] = grade
unique_subjects = set(subjects)
print("\n========= REPORT CARD =========")
print(f"Name: {student['name']}")
print(f"Roll Number: {student['roll']}")
print(f"Subjects: {student['subjects']}")
print(f"Marks: {student['marks']}")
print(f"Unique Subjects: {unique_subjects}")
print(f"Total Marks: {student['total']}")
print(f"Average: {student['average']:.2f}")
print(f"Grade: {student['grade']}")
print("==========THANK YOU======================")