student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}

student_grades = {}

for student in student_scores: 
    name = student
    note = student_scores[student]
    if note >= 90:
        student_grades[name] = "Outstanding"
    elif note >= 80:
        student_grades[name] = "Exceeds Expectations"
    elif note >= 70:
        student_grades[name] = "Acceptable"
    else:
        student_grades[name] = "Fail" 
print(student_grades)
