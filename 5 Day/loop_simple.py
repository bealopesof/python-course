# fruits = ["apple", "banana", "cherry"]	

# for fruit in fruits: 
#     print(fruit)
#     print(fruit + " pie")

# students_scores = [90, 85, 78, 92, 88, 95, 80, 75, 89, 91, 84, 87, 93, 96, 82]

# total_exam_score = sum(students_scores)

# sum = 0 
# for score in students_scores: 
#     sum += score 

# print(sum) 

students_scores = [90, 85, 78, 92, 88, 95, 80, 75, 89, 91, 84, 87, 93, 96, 82]

max_score = 0 
for score in students_scores:
    if score > max_score:
        max_score = score


print(max_score)