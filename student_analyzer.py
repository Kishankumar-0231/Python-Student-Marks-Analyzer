
import csv

print("================================")
print("      STUDENT MARKS ANALYZER")
print("================================")

student_count = int(input("How many students? "))

if student_count <= 0:
    print("Please enter at least 1 student.")
    exit()

passed_count = 0
failed_count = 0
highest_marks = -1
lowest_marks = 501
highest_student = ""
lowest_student = ""
student_records = []

for student in range(student_count):

    print("\nStudent Number:", student + 1)

    name = input("Enter student name: ")
    print("Welcome", name)

    print("\nEnter marks for 5 subjects")

    english = int(input("English marks: "))
    if english < 0 or english > 100:
        print("Invalid marks! Please enter marks between 0 and 100.")
        exit()

    kannada = int(input("Kannada marks: "))
    if kannada < 0 or kannada > 100:
        print("Invalid marks! Please enter marks between 0 and 100.")
        exit()

    python = int(input("Python marks: "))
    if python < 0 or python > 100:
        print("Invalid marks! Please enter marks between 0 and 100.")
        exit()

    sql = int(input("SQL marks: "))
    if sql < 0 or sql > 100:
        print("Invalid marks! Please enter marks between 0 and 100.")
        exit()

    computer = int(input("Computer marks: "))
    if computer < 0 or computer > 100:
        print("Invalid marks! Please enter marks between 0 and 100.")
        exit()

    total = english + kannada + python + sql + computer

    if total > highest_marks:
        highest_marks = total
        highest_student = name

    if total < lowest_marks:
        lowest_marks = total
        lowest_student = name

    average = total / 5
    percentage = round((total / 500) * 100, 2)

    print("\n========== STUDENT RESULT ==========")
    print("Student Name:", name)
    print("Total Marks:", total, "/ 500")
    print("Average Marks:", average)

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 35:
        grade = "D"
    else:
        grade = "F"

    print("Grade:", grade)

    if english >= 35 and kannada >= 35 and python >= 35 and sql >= 35 and computer >= 35:
        result = "PASS"
        passed_count += 1
    else:
        result = "FAIL"
        failed_count += 1

    print("Result:", result)

    print("\n========== SUBJECT-WISE REPORT ==========")
    print("English:", english)
    print("Kannada:", kannada)
    print("Python:", python)
    print("SQL:", sql)
    print("Computer:", computer)
    print("Percentage:", percentage, "%")

    student_records.append([
        name, english, kannada, python, sql,
        computer, total, average, percentage,
        grade, result
    ])

print("\n========== TOP PERFORMERS ==========")
print("Highest Scoring Student:", highest_student)
print("Highest Marks:", highest_marks)
print("Lowest Scoring Student:", lowest_student)
print("Lowest Marks:", lowest_marks)

with open("student_results.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Name", "English", "Kannada", "Python", "SQL",
        "Computer", "Total", "Average", "Percentage",
        "Grade", "Result"
    ])

    writer.writerows(student_records)

print("\nAll student results completed!")

print("\n========== CLASS SUMMARY ==========")
print("Total Students:", student_count)
print("Students Passed:", passed_count)
print("Students Failed:", failed_count)
