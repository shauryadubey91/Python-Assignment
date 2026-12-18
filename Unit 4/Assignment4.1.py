# Name: SAURYA DUBEY
# Roll Number: RU-25-11318
# Unit: 4
# Question Number: 4.1
# Program Name:  Multi-File Log Analyzer & Report Generator

import datetime
from collections import Counter

# Step 1: Generate Server Log File

logs = [
    "2026-12-01 INFO Server Started Successfully",
    "2026-12-01 INFO User Login Successful",
    "2026-12-01 WARNING High Memory Usage",
    "2026-12-01 ERROR Database Connection Failed",
    "2026-12-01 INFO Request Processed",
    "2026-12-01 INFO Server Running",
    "2026-12-01 WARNING CPU Usage High",
    "2026-12-01 ERROR File Not Found",
    "2026-12-01 INFO User Logout",
    "2026-12-01 INFO Request Completed",
    "2026-12-01 WARNING Disk Space Low",
    "2026-12-01 ERROR Network Failure",
    "2026-12-01 INFO Server Active",
    "2026-12-01 INFO Data Saved",
    "2026-12-01 WARNING Slow Response",
    "2026-12-01 ERROR Access Denied",
    "2026-12-01 INFO Backup Completed",
    "2026-12-01 INFO User Login",
    "2026-12-01 WARNING Memory Warning",
    "2026-12-01 ERROR Server Timeout"
]

with open("server.log", "w") as file:
    for line in logs:
        file.write(line + "\n")

print("Server Log File Created Successfully!")

# Step 2: Read Log File

with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()

total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)

# Step 3: Count Severity Levels

severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

words = []

for line in lines:

    for level in severity:
        if level in line:
            severity[level] += 1

    words.extend(line.split())

# Step 4: Find Top 5 Frequent Words

word_count = Counter(
    word.lower().strip(".,:;!?")
    for word in words
)

top_words = word_count.most_common(5)

# Step 5: Generate Report

with open("report.txt", "w") as file:

    file.write("SERVER LOG ANALYSIS REPORT\n")
    file.write("==========================\n")

    file.write(f"Total Lines: {total_lines}\n")
    file.write(f"Total Words: {total_words}\n")
    file.write(f"Total Characters: {total_characters}\n")

    file.write("\nSeverity Count:\n")

    for level, count in severity.items():
        file.write(f"{level}: {count}\n")

    file.write("\nTop 5 Frequent Words:\n")

    for word, count in top_words:
        file.write(f"{word}: {count}\n")

print("Report Generated Successfully!")

# Step 6: Append Audit Log

with open("audit.txt", "a") as file:

    file.write(
        "Execution Time: "
        + str(datetime.datetime.now())
        + "\n"
    )

print("Audit Log Updated!")