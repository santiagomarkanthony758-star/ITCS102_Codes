def print_statements():
    while True:
        print("\n--- PRINT STATEMENTS ---")
        print("1. Display Hello World")
        print("2. Display my name")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Hello World!")
        elif choice == "2":
            print("My name is Santiago.")
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please try again.")


def variables():
    while True:
        print("\n--- VARIABLES ---")
        print("1. Show a name variable")
        print("2. Show different variable types")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = "Santiago"
            print("Name:", name)
        elif choice == "2":
            name = "Santiago"
            age = 18
            grade = 95.5
            print("Name:", name)
            print("Age:", age)
            print("Grade:", grade)
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please try again.")


def operators():
    while True:
        print("\n--- OPERATORS ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Comparison")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "6":
            break
        elif choice in ["1", "2", "3", "4", "5"]:
            first = float(input("Enter first number: "))
            second = float(input("Enter second number: "))

            if choice == "1":
                print("Answer:", first + second)
            elif choice == "2":
                print("Answer:", first - second)
            elif choice == "3":
                print("Answer:", first * second)
            elif choice == "4":
                if second == 0:
                    print("Cannot divide by zero.")
                else:
                    print("Answer:", first / second)
            elif choice == "5":
                print("Is the first number greater?", first > second)
        else:
            print("Invalid choice. Please try again.")


def conditionals():
    while True:
        print("\n--- CONDITIONALS ---")
        print("1. Check if a number is positive or negative")
        print("2. Check if a person can vote")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            number = float(input("Enter a number: "))
            if number > 0:
                print("The number is positive.")
            elif number < 0:
                print("The number is negative.")
            else:
                print("The number is zero.")
        elif choice == "2":
            age = int(input("Enter your age: "))
            if age >= 18:
                print("You can vote.")
            else:
                print("You cannot vote yet.")
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please try again.")


def loops():
    while True:
        print("\n--- LOOPS ---")
        print("1. For loop example")
        print("2. While loop example")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            for number in range(1, 6):
                print(number)
        elif choice == "2":
            number = 1
            while number <= 5:
                print(number)
                number = number + 1
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please try again.")


def lists():
    fruits = ["Apple", "Banana", "Mango"]

    while True:
        print("\n--- LISTS ---")
        print("1. Show list")
        print("2. Add a fruit")
        print("3. Remove a fruit")
        print("4. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Fruit list:", fruits)
        elif choice == "2":
            new_fruit = input("Enter fruit to add: ")
            fruits.append(new_fruit)
            print("Fruit added.")
        elif choice == "3":
            fruit = input("Enter fruit to remove: ")
            if fruit in fruits:
                fruits.remove(fruit)
                print("Fruit removed.")
            else:
                print("Fruit is not in the list.")
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")


def say_hello(name):
    print("Hello,", name)


def add_numbers(first, second):
    return first + second


def functions():
    while True:
        print("\n--- FUNCTIONS ---")
        print("1. Function with a parameter")
        print("2. Function that returns a value")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter your name: ")
            say_hello(name)
        elif choice == "2":
            first = float(input("Enter first number: "))
            second = float(input("Enter second number: "))
            answer = add_numbers(first, second)
            print("The sum is:", answer)
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please try again.")


def run_own_program():
    print("\n--- RUN YOUR OWN PROGRAM ---")
    print("Enter one Python statement or command.")
    print("Example: print('Hello from my program!')")
    print("Only run code that you understand and trust.")

    user_code = input("Enter your Python code: ")

    try:
        exec(user_code)
    except Exception as error:
        print("There is an error in your code:", error)


# Main Menu
while True:
    print("\n================================")
    print("     PYTHON FUNDAMENTALS")
    print("================================")
    print("1. Print Statements")
    print("2. Variables")
    print("3. Operators")
    print("4. Conditionals")
    print("5. Loops")
    print("6. Lists")
    print("7. Functions")
    print("8. Run Your Own Program")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print_statements()
    elif choice == "2":
        variables()
    elif choice == "3":
        operators()
    elif choice == "4":
        conditionals()
    elif choice == "5":
        loops()
    elif choice == "6":
        lists()
    elif choice == "7":
        functions()
    elif choice == "8":
        run_own_program()
    elif choice == "9":
        print("Thank you for using the program!")
        break
    else:
        print("Invalid choice. Please choose from 1 to 9.")
