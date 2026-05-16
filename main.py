# CLI Simple Calculator
import math

while True:
    print("\nChoose Operation:")
    print("0. Exit")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Modulus")
    print("8. Floor Division")
    print("9. Percentage")
    print("10. Factorial")
    print("11. Trigonometry")
    print("12. Constants")
    choice = input("Enter your choice (0-12): ")

    # Exit
    if choice == "0":
        print("Program closed")
        break

    # Addition

    elif choice == "1":
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Your result is: ", num1 + num2)
        except ValueError:
            print("Invalid Input. Try again.")

    # Subtraction

    elif choice == "2":
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Your result is: ", num1 - num2)
        except ValueError:
            print("Invalid Input. Try again.")

    # Multiplication

    elif choice == "3":
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Your result is: ", num1 * num2)
        except ValueError:
            print("Invalid Input. Try again.")

    # Division

    elif choice == "4":
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Your result is: ", num1 / num2)
        except ZeroDivisionError:
            print("Cannot divide by zero")
        except ValueError:
            print("Invalid Input. Try again.")

    # Power

    elif choice == "5":
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Your result is: ", num1 ** num2)
        except ZeroDivisionError:
            print("Cannot raise zero to a negative power")
        except ValueError:
            print("Invalid Input. Try again.")

    # Square Root

    elif choice == "6":
        try:
            num = float(input("Enter  number: "))
            if num < 0:
                print("This is imaginary number")
            else:
                result = math.sqrt(num)
                print("Your result is: ", result)
        except ValueError:
            print("Invalid Input. Try again.")

    # Modulus
    elif choice == "7":
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Your result is: ", num1 % num2)
        except ZeroDivisionError:
            print("Cannot divide by zero")
        except ValueError:
            print("Invalid Input. Try again.")


    # Floor Division

    elif choice == "8":
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Your result is: ", num1 // num2)
        except ZeroDivisionError:
            print("Cannot divide by zero")
        except ValueError:
            print("Invalid Input. Try again.")


    # Percentage

    elif choice == "9":
        try:
            part = float(input("Enter the part Value:"))
            whole = float(input("Enter the whole Value:"))
            if whole == 0:
                print("whole value cannot be  zero")
            else:
                result = (part / whole) * 100
                print("Your result is: ", result,"%")
        except ValueError:
            print("Invalid Input. Try again.")

    # Factorial

    elif choice == "10":
        try:
            num = float(input("Enter the number:"))
            if num < 0:
                print("Factorial is not defined for negative numbers")
            elif num != int(num):
                print("Factorial only works for whole numbers")
            else:
                print("Your result is: ", math.factorial(int(num)))
        except ValueError:
            print("Invalid Input. Try again.")

    # Trigonometry

    elif choice == "11":
        print("1.sine")
        print("2.cosine")
        print("3.tan")
        print("4.Exit")
        option = input("Enter your choice (1-4): ")
        # Exit Trigonometry

        if option == "4":
            continue

        try:
            num = float(input("Enter angle in degrees:"))
            rad = math.radians(num)

            # Sine

            if option == "1":
                print(f"sin of {num} is {math.sin(rad)}")

            # Cosine

            elif option == "2":
                print(f"cosine of {num} is {math.cos(rad)}")

            # Tangent

            elif option == "3":

                if abs((num % 180) - 90) < 1e-9:

                    print("tangent is undefined at this angle")

                else:

                    print(f"tan of {num} is {math.tan(rad)}")
            else:
                print("Invalid Trig Choice. Try again.")
        except ValueError:
            print("Invalid Input. Try again.")



    # Constants

    elif choice == "12":
        print("pi = ", math.pi)
        print("e = ", math.e)

    # Invalid menu choice
    else:
        print("Invalid Choice. Try Again.")
print("Thanks for using this Calculator.")
