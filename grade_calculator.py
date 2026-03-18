# Student Grade Calculator
# Name: Sourabh Umre
# Week 2 Project

# -------------------------------
# Function to calculate grade
# -------------------------------
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

# -------------------------------
# Function to give comment
# -------------------------------
def grade_comment(grade):
    if grade == "A":
        return "Excellent work!"
    elif grade == "B":
        return "Good job!"
    elif grade == "C":
        return "Average performance"
    elif grade == "D":
        return "Need improvement"
    else:
        return "Poor performance"

# -------------------------------
# Main Program Starts
# -------------------------------

students = []

# Input: number of students
while True:
    try:
        total = int(input("Enter number of students: "))
        if total > 0:
            break
        else:
            print("Please enter a positive number.")
    except:
        print("Invalid input! Enter a number.")

# Collect student data
for i in range(total):
    print(f"\n--- Student {i+1} ---")

    name = input("Enter name: ")

    marks = []
    for j in range(3):
        while True:
            try:
                m = float(input(f"Enter marks for subject {j+1}: "))
                if 0 <= m <= 100:
                    marks.append(m)
                    break
                else:
                    print("Marks should be between 0 and 100.")
            except:
                print("Invalid input! Enter numbers only.")

    avg = sum(marks) / 3
    grade = calculate_grade(avg)
    comment = grade_comment(grade)

    students.append({
        "name": name,
        "marks": marks,
        "avg": avg,
        "grade": grade,
        "comment": comment
    })

# -------------------------------
# Calculate Statistics
# -------------------------------
averages = [s["avg"] for s in students]

highest = max(averages)
lowest = min(averages)
class_avg = sum(averages) / len(averages)

# -------------------------------
# Display Results
# -------------------------------
print("\n\n===== STUDENT REPORT =====")
print("Name\tAvg\tGrade\tComment")
print("-" * 40)

for s in students:
    print(f"{s['name']}\t{round(s['avg'],2)}\t{s['grade']}\t{s['comment']}")

print("\n===== CLASS STATS =====")
print(f"Class Average: {round(class_avg,2)}")
print(f"Highest Avg: {round(highest,2)}")
print(f"Lowest Avg: {round(lowest,2)}")

# -------------------------------
# Search Feature
# -------------------------------
search_name = input("\nEnter student name to search: ")

found = False
for s in students:
    if s["name"].lower() == search_name.lower():
        print("\nStudent Found!")
        print(s)
        found = True
        break

if not found:
    print("Student not found.")

# -------------------------------
# Save to File
# -------------------------------
save = input("\nDo you want to save results to file? (yes/no): ")

if save.lower() == "yes":
    with open("results.txt", "w") as f:
        for s in students:
            f.write(f"{s['name']} - Avg: {s['avg']} - Grade: {s['grade']}\n")
    print("Data saved to results.txt")

print("\nProgram finished.")