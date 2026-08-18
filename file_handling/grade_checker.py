def grade_Checker(grade):
    if grade >= 90:
        return "A"
    elif grade >= 80 and grade < 90:
        return "B"
    elif grade >= 70 and grade < 80:
        return "C"
    elif grade >= 60 and grade < 70:
        return "D"
    else:
        return "F"
choice = input("Do you want to check a student's grade? (Y/N): ").upper()
while choice == 'Y':
    if choice == 'Y':
        grade = int(input("Enter the student's Score: "))
        letter_grade = grade_Checker(grade)
        print(f"The letter grade for {grade} is: {letter_grade}")
    else:
        print("Thank you for using the grade checker.")
        break
    continue_choice = input("Do you want to check another student's grade? (Y/N): ").upper()
    if continue_choice != 'Y':
        break
print("Thank you for using the grade checker.")