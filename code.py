# Simple Calculator 
print("======= Welcome ========")
print("========================")

def addition(num1,num2):
    return f"Total is = {num1+num2}"

def subtraction(num1,num2):
    return f"Final Result is = {num1-num2} "

def multiply(num1, num2):
    return f"Final Result is = {num1*num2}"

def divide(num1,num2):
    try: 
        return num1 / num2
    except ZeroDivisionError:
        return "Can't Divide By Zero"


def logic():
    while True:
        try:
            num1 = float(input("Please Enter First Number : "))
            break
        except ValueError:
            print("Invalid Input. Please Enter a Valid Number")

    while True:
        try:
            num2 = float(input("Please Enter Second Number : "))
            break
        except ValueError:
            print("Invalid Input. Please Enter a Valid Number")

    print('Operations available are : + , - , * , /')
    operator = input("Please Choose operation : ").strip()
    match operator:
        case "+":
            print(addition(num1,num2))
        case "-":
            print(subtraction(num1,num2))
        case "*":
            print(multiply(num1,num2))
        case "/":
            print(divide(num1,num2))
        case _ :
            print("Invalid Operation")


def main():
    while True:
        logic()
        choice = input("\nDo you want to continue? (y/n): ").strip().lower()
        if choice == 'n':
            print("Thank you for using the calculator. Goodbye!")
            break
        elif choice == 'y':
            continue
        else:
            print("Invalid input. Please enter 'y' for yes or 'n' for no.")


main()