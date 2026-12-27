

students = {
    "Vivek": [85, 90, 78],
    "Rahul": [65, 70, 60],
    "Arjun": [35, 40, 30],
    "Priya": [95, 92, 98],
    "Sneha": [50, 55, 45]
}




print("====================================")
print("       STUDENT GRADE ANALYZER")
print("====================================")




for name, marks in students.items():

    total = sum(marks)

    average = total / len(marks)

 

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"


    if average >= 40:
        result = "PASS"
    else:
        result = "FAIL"


    print("\nStudent Name:", name)
    print("Marks:", marks)
    print("Total Marks:", total)
    print("Average Marks:", round(average, 2))
    print("Grade:", grade)
    print("Result:", result)

    print("------------------------------------")


print("       REPORT COMPLETED")
print("====================================")