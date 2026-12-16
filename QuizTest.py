students = {
    "Aarav": [85, 90, 78],
    "Priya": [72, 68, 75],
    "Rohan": [45, 52, 48],
    "Sneha": [95, 92, 98],
    "Manish": [60, 65, 70]
}

print("========= Student Averages ==========")

for name in students:
    average = (students[name][0]+students[name][1]+students[name][2])/3
    if (average>=80):
        grade = "Topper"
    if (average >=60 and average<=79):
        grade = "Pass"
    if (average <60):
        grade = "Needs Improvement"
    
    print(f"{name}: {average:.2f} - {grade}")