
def addition(num1 , num2):
    return num1+num2

def subtraction(num1 , num2):
    return num1-num2

def multiplication(num1 ,num2):
    return num1*num2

def division(num1 , num2):
     try : 
         return num1/num2
     except ZeroDivisionError:                                                   #ZeroDivisionError is a built-in exception in Python that is raised when a division operation is performed with zero as the divisor.
         return "Error: Division by zero or negative numbers is not allowed ."

continue_choice = 'Y'
while continue_choice == 'Y':
    print("Select operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice (1/2/3/4/5): ")

    if choice in ['1', '2', '3', '4']:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == '1':
            print(f"The result of addition is: {addition(num1, num2)}")
        elif choice == '2':
            print(f"The result of subtraction is: {subtraction(num1, num2)}")
        elif choice == '3':
            print(f"The result of multiplication is: {multiplication(num1, num2)}")
        elif choice == '4':
            print(f"The result of division is: {division(num1, num2)}")
    elif choice == '5':
        print("Exiting the calculator. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
    print("If you want to continue, please enter Y and if you want to exit, please enter N.")
    continue_choice = input().upper()
    
