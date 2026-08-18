student_Data = {}

def new_Student(name, grade):
    student_Data[name] = grade
    print(f"Student {name} with grade {grade} has been added.")

def get_Student(name):
    if name in student_Data:
        updated_grade = input(f"Enter the updated grade for {name}: ")
        student_Data[name] = updated_grade
        return f"Student {name} has been updated with grade {updated_grade}."
    else:
        return f"Student {name} not found."

def all_Students():
    if student_Data:
        return student_Data
    else:
        return "No students found."

continue_choice = 'Y'
while continue_choice == 'Y':

    choice = input("Enter your choice \n 1: Add Student \n 2: Update Student Grade \n 3: All Students Grades:\n")
    if choice == '1':
        number_of_students = int(input("Enter the number of students you want to add: "))
        for _ in range(number_of_students):
            name = input("Enter student name: ")
            grade = input("Enter student grade: ")
            new_Student(name, grade)
        
    elif choice == '2':
        name = input("Enter student name to update: ")
        print(get_Student(name))
        
    elif choice == '3':
        print(all_Students())
        
    else:
        print("Invalid choice. Please try again.")
        continue
    print("If you want to continue, please enter Y and if you want to exit, please enter N.")
    continue_choice = input().upper()
         
print("Thank you for using the student management system.")
    

