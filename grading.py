def get_letter_grade(grade):
    if grade >= 90:
        return "A"
    elif grade >= 80:
        return "B"
    elif grade >= 75:
        return "C" 
    elif grade >= 60:
        return "D"
    else:
        return "F"
    
def check_pass_or_fail (grade):
    if grade >= 75:
        return "PASSED"
    else:
        return "FAILED"

def save_student_record(first_name, last_name, grade, letter_grade, status):
    with open('C:\\prelim\\students_grade.txt', 'a') as file:
        file.write(f"First Name: {first_name}, Last Name: {last_name}, Grade: {grade}, Letter: {letter_grade}, Status: {status}\n")

while True:
    first_name = input("Enter the students first name: ") 
    last_name = input("Enter the students last name: ")
    grade = int(input("Enter students grade: ")) 

    letter_grade = get_letter_grade (grade)
    status = check_pass_or_fail (grade)

    print(f"Letter Grade: {letter_grade}")
    print(f"status: {status}")

    save_student_record(first_name, last_name, grade, letter_grade, status)     

    choice = input ("Do you want to add another student? (yes/no): ").lower()
    if choice != 'yes':
        print("Student grades saved.")
        break