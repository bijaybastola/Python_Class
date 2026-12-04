#Grade Classifier

marks = input("Enter the student's scores : ").split(",")

grades = []

for mark in marks:
    score = float(mark)
    
    if score < 60 :
        grade = "F"
    elif 60 <= score <=69 :
        grade = "D"
    elif 70 <= score <= 79  :
        grade = "C"
    elif 80 <= score <=89 :
        grade = "B"
    else:
        grade = "A"

    grades.append(f"{score:.1f} - {grade}")    

print("Student Grades:")
for result in grades:
    print(result)
