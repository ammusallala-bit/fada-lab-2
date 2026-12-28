import csv
import json


# Function to calculate total, average, and grade
def calculate_grade(marks):
    total = sum(marks)
    average = round(total / len(marks), 2)

    if total >= 240:
        grade = "A"
    elif total >= 180:
        grade = "B"
    elif total >= 120:
        grade = "C"
    else:
        grade = "F"

    return total, average, grade


# 1. Create sample CSV file with student marks
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Name", "Python", "DBMS", "AI"])
    writer.writerow([101, "Ananya", 92, 88, 94])
    writer.writerow([102, "Karthik", 74, 68, 76])
    writer.writerow([103, "Meera", 45, 52, 48])
    writer.writerow([104, "Rohan", 81, 79, 85])
    writer.writerow([105, "Divya", 32, 38, 35])


# 2. Create supplementary JSON file with attendance details
supplementary = {
    "101": {"attendance": 96, "status": "Eligible"},
    "102": {"attendance": 88, "status": "Eligible"},
    "103": {"attendance": 76, "status": "Eligible"},
    "104": {"attendance": 91, "status": "Eligible"},
    "105": {"attendance": 64, "status": "Shortage"},
}

with open("data.json", "w") as file:
    json.dump(supplementary, file, indent=4)


# 3. Read supplementary JSON data
with open("data.json", "r") as file:
    extra_data = json.load(file)


# 4. Read CSV and combine with JSON data
students = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        marks = [
            int(row["Python"]),
            int(row["DBMS"]),
            int(row["AI"]),
        ]

        total, average, grade = calculate_grade(marks)
        student_info = extra_data[row["ID"]]

        student = {
            "ID": row["ID"],
            "Name": row["Name"],
            "Total": total,
            "Average": average,
            "Grade": grade,
            "Attendance": student_info["attendance"],
            "Status": student_info["status"],
        }

        students.append(student)


# 5. Display combined student records
print("Processed Student Results:")
for student in students:
    print(student)


# 6. Save combined results into JSON
with open("result.json", "w") as file:
    json.dump(students, file, indent=4)

print("\nResults saved successfully to result.json!")
