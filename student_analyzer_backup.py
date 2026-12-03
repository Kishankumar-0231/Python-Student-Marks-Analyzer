print("================================")
print("      STUDENT MARKS ANALYZER")
print("================================")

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
sql = int(input("SQL marks: "))

computer = int(input("Computer marks: "))

if computer < 0 or computer > 100:
    print("Invalid marks! Please enter marks between 0 and 100.")
    exit()
total = english + kannada + python + sql + computer

average = total / 5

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
    print("Result: PASS")
else:
    print("Result: FAIL")

print("\n========== SUBJECT-WISE REPORT ==========")
print("English:", english)
print("Kannada:", kannada)
print("Python:", python)
print("SQL:", sql)
print("Computer:", computer)
average = total / 5 
percentage = (total / 500) * 100
print("Percentage:", percentage, "%")
