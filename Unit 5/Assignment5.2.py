# Name: SAURYA DUBEY
# Roll Number: RU-25-11318
# Unit: 5
# Question Number: 5.2
# Program Name: Multi-Chart Student Performance Report
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create Student Dataset
data = {
    'Student': [
        'Aman', 'Rahul', 'Priya', 'Sneha', 'Rohit',
        'Anjali', 'Vikas', 'Neha', 'Karan', 'Pooja',
        'Arjun', 'Simran', 'Deepak', 'Riya', 'Mohit',
        'Sakshi', 'Varun', 'Isha', 'Nikhil', 'Tanya'
    ],

    'Python': [
        85, 78, 92, 65, 55, 88, 72, 95, 45, 80,
        68, 90, 75, 82, 60, 94, 70, 86, 50, 77
    ],

    'Maths': [
        78, 85, 95, 70, 60, 82, 75, 90, 50, 85,
        72, 88, 68, 80, 65, 92, 74, 89, 55, 79
    ],

    'English': [
        88, 75, 90, 80, 65, 85, 78, 92, 55, 82,
        70, 95, 72, 86, 62, 90, 76, 88, 58, 81
    ],

    'Science': [
        82, 80, 94, 68, 58, 90, 76, 96, 48, 84,
        65, 92, 73, 85, 63, 95, 72, 87, 52, 78
    ],

    'Computer': [
        95, 88, 98, 75, 62, 92, 85, 99, 52, 90,
        78, 96, 80, 91, 68, 97, 82, 94, 58, 86
    ]
}

df = pd.DataFrame(data)

print("Student Performance Dataset:")
print(df)

# Step 2: Calculate Subject Averages
subjects = ['Python', 'Maths', 'English', 'Science', 'Computer']

subject_average = df[subjects].mean()

print("\nSubject-wise Average Marks:")
print(subject_average)

# Step 3: Calculate Total Marks
df['Total'] = df[subjects].sum(axis=1)

# Step 4: Calculate Percentage
df['Percentage'] = df['Total'] / 5

# Step 5: Assign Grades
def calculate_grade(percentage):

    if percentage >= 90:
        return 'A'
    elif percentage >= 75:
        return 'B'
    elif percentage >= 60:
        return 'C'
    elif percentage >= 40:
        return 'D'
    else:
        return 'F'

df['Grade'] = df['Percentage'].apply(calculate_grade)

print("\nFinal Student Report:")
print(df)

# Step 6: Grade Distribution
grade_count = df['Grade'].value_counts()

print("\nGrade Distribution:")
print(grade_count)

# ----------------------------------
# CHART 1: GROUPED BAR CHART
# ----------------------------------

plt.figure(figsize=(9, 6))

plt.bar(
    subjects,
    subject_average.values,
    label='Average Marks'
)

for i, value in enumerate(subject_average.values):
    plt.text(i, value + 1, f'{value:.1f}', ha='center')

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.legend()
plt.grid(axis='y', linestyle='--')

plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)

plt.show()

# ----------------------------------
# CHART 2: PIE CHART
# ----------------------------------

plt.figure(figsize=(7, 7))

explode = [0.1 if grade == grade_count.idxmax() else 0
           for grade in grade_count.index]

plt.pie(
    grade_count.values,
    labels=grade_count.index,
    autopct='%1.1f%%',
    explode=explode,
    startangle=90,
    shadow=True
)

plt.title("Student Grade Distribution")
plt.legend(title="Grades")

plt.tight_layout()
plt.savefig("pie_chart.png", dpi=300)

plt.show()

# ----------------------------------
# CHART 3: HISTOGRAM
# ----------------------------------

plt.figure(figsize=(9, 6))

plt.hist(
    df['Percentage'],
    bins=8,
    edgecolor='black'
)

plt.title("Distribution of Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")

plt.grid(axis='y', linestyle='--')

plt.tight_layout()
plt.savefig("histogram.png", dpi=300)

plt.show()

# Step 7: Save Student Report
df.to_csv("student_report.csv", index=False)

print("\nAll Charts and Student Report Saved Successfully!")