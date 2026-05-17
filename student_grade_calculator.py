print("Student Grade Calculator")
print("------------------------")


def calculate_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "E"


def check_result(average):
    if average >= 50:
        return "Pass"
    return "Fail"


student_name = input("Enter student name: ")

math_score = int(input("Enter Math score: "))
english_score = int(input("Enter English score: "))
science_score = int(input("Enter Science score: "))

total_score = math_score + english_score + science_score

average_score = total_score / 3

grade = calculate_grade(average_score)

result = check_result(average_score)

print()
print("Student Report")
print("--------------")
print(f"Student Name: {student_name}")
print(f"Math Score: {math_score}")
print(f"English Score: {english_score}")
print(f"Science Score: {science_score}")
print(f"Total Score: {total_score}")
print(f"Average Score: {round(average_score, 2)}")
print(f"Grade: {grade}")
print(f"Result: {result}")
