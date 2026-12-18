# Name: SAURYA DUBEY
# Roll Number: RU-25-11318
# Unit: 1
# Question Number: 1.3
# Program Name:  Immutable Student Gradebook Analytics

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    print("\nEnter Student Details")

    roll = int(input("Enter Roll Number: "))
    name = input("Enter Name: ")

    marks = []

    for j in range(4):
        m = float(input(f"Enter marks of subject {j+1}: "))
        marks.append(m)

    student = (roll, name, tuple(marks))
    students.append(student)

# Convert into nested tuple
students = tuple(students)

results = []

print("\n===== STUDENT RESULT =====")

for roll, name, marks in students:

    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    results.append((name, percentage, grade, total))

    print("\nRoll Number:", roll)
    print("Name:", name)
    print("Total Marks:", total)
    print("Percentage:", percentage)
    print("Grade:", grade)

# Topper and lowest scorer
topper = max(results, key=lambda x: x[1])
lowest = min(results, key=lambda x: x[1])

print("\n===== CLASS ANALYTICS =====")

print("Class Topper:", topper[0])
print("Highest Percentage:", topper[1])

print("Lowest Scorer:", lowest[0])
print("Lowest Percentage:", lowest[1])

# Subject-wise average
print("\n===== SUBJECT AVERAGES =====")

for i in range(4):
    total = 0

    for roll, name, marks in students:
        total += marks[i]

    average = total / n

    print(f"Subject {i+1} Average: {average:.2f}")

# Passing all subjects
count = 0

for roll, name, marks in students:
    if all(m >= 40 for m in marks):
        count += 1

print("\nStudents Passing All Subjects:", count)

# Ranking students
ranked = sorted(results, key=lambda x: x[1], reverse=True)

ranked_names = tuple(student[0] for student in ranked)

print("\n===== STUDENT RANKING =====")

for i, student in enumerate(ranked, start=1):
    print(f"Rank {i}: {student[0]} - {student[1]:.2f}%")

print("\nRanked Tuple:", ranked_names)