#=================| INTERACTIVE MENU PROGRAM |=================

student_name = input("Enter your name: ")
student_section = input("Enter your section: ")
want_lesson = input("Would you like to start the program and learn Python? (YES/NO): ").strip().upper()

display_name = student_name.title()
display_section = student_section.title()
print(f"\nStudent: {display_name}\nSection: {display_section}\n")

if want_lesson == "NO":
    print("Come back next time!")
elif want_lesson != "YES":
    print("Type YES or NO only.")

while want_lesson == "YES":
    print("\n===============| MAIN MENU |===============")
    print("1. Printing Statements in Python")
    print("2. Variables in Python")
    print("3. Conditional Statements in Python")
    print("4. Looping Statements in Python")
    print("5. Lists (Arrays) in Python")
    print("6. Dictionaries in Python")
    print("7. Functions in Python")
    print("8. Exit\n")
    main_choice = input("Pick a topic: ")

    #---------------------------------------------------------
    # 1. PRINTING
    #---------------------------------------------------------
    if main_choice == "1":
        while True:
            print("\n===============| PRINTING |===============")
            print("1. Definition")
            print("2. Basic printing")
            print("3. Strings and concatenation")
            print("4. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("It displays text, variables, and other\nobjects on the standard output device,\nusually the console or terminal. It also\nprovides parameters to customize separators,\nline endings, output streams, and buffering.")

            elif pick == "2":
                print("\n------------ Basic Printing ------------")
                print("Example Code:")
                print('print("Blue")\nprint("Cyan")\nprint("Violet")')
                print("\n Example Output:\nBlue\nCyan\nViolet")
                print("----------------------------------------")

            elif pick == "3":
                print("\n------- Strings and Concatenation -------")
                print("Variable\tValue")
                print('first  \t=\t"Pwede"\nsecond \t=\t"Na"\nthird  \t=\t"Mangarap"')
                print('\nExample Code:\nprint(first + " " + second + " " + third)')
                print("\nExample Output:\nPwede Na Mangarap")
                print("\nPrinting a new line:")
                print('print("Line one\\nLine two\\nLine three")')
                print("\nExample Output:\nLine one\nLine two\nLine three")
                print("----------------------------------------")

            elif pick == "4":
                break
            else:
                print("Invalid choice, try again.")

    #---------------------------------------------------------
    # 2. VARIABLES
    #---------------------------------------------------------
    elif main_choice == "2":
        while True:
            print("\n===============| VARIABLES |===============")
            print("1. Definition")
            print("2. Computing with variables (sample)")
            print("3. Explanation of the code")
            print("4. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("A label or symbolic name that points\nto an object stored in memory.")

            elif pick == "2":
                print("\n----------------------------------------")
                print("Enter the length: 10")
                print("Enter the width: 5")
                print("Area of the rectangle: 50")
                print("----------------------------------------")

            elif pick == "3":
                print("\n----------------------------------------")
                print('length = int(input("Enter the length: "))')
                print('width = int(input("Enter the width: "))')
                print("area = length * width")
                print('print("Area of the rectangle:", area)')
                print("\nlength and width store the numbers typed in,")
                print("area stores their product, and print shows it.")
                print("----------------------------------------")

            elif pick == "4":
                break
            
            else:
                print("Invalid choice, try again.")

    #---------------------------------------------------------
    # 3. CONDITIONAL STATEMENTS
    #---------------------------------------------------------
    elif main_choice == "3":
        while True:
            print("\n==========| CONDITIONAL STATEMENTS |==========")
            print("1. Definition")
            print("2. Sample program")
            print("3. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("Conditional statements control program flow\nby executing code only when certain conditions\nare met. They rely on Boolean expressions that\nevaluate to True or False.")

            elif pick == "2":
                print("\n----------------------------------------")
                print("EXAMPLE: Body Temperature Checker\n")
                print('temperature = float(input("Input body temperature in Celsius: "))\n')

                print("if temperature >=34 and temperature <=37:") #35 and 36
                print('\tprint("Body temperature normal.")')
                print("elif temperature >=36 and temperature <=39:") #37 and 38
                print('\tprint("Body temperature high.")')
                print("elif temperature >=38 and temperature <=41:") #39 and 40
                print('\tprint("Body temperature too high.")')
                print("else:")
                print('\tprint("Invalid input.")\n')

                print("OUTPUT:")
                print("Temperature = 35-36 -->\tBody temperature normal.")
                print("Temperature = 37-38 -->\tBody temperature high.")
                print("Temperature = 39-40 -->\tBody temperature too high.")
                print("Temperature = 41... -->\tInvalid input.")
                print("----------------------------------------\n")

                try:
                    pass
                    temperature = float(input("Input body temperature in Celsius: "))

                    if temperature >=34 and temperature <=37:
                        print("Body temperature normal.")
                    elif temperature >=36 and temperature <=39:
                        print("Body temperature high.")
                    elif temperature >=38 and temperature <=41:
                        print("Body temperature too high.")
                    else:
                        print("Invalid input. Are you okay?")

                except ValueError:
                    print("Invalid input.")
                    
                print("----------------------------------------\n")

                # Make this part interactive for the users.

            elif pick == "3":
                break
            else:
                print("Invalid choice, try again.")

    #---------------------------------------------------------
    # 4. LOOPING STATEMENTS
    #---------------------------------------------------------
    elif main_choice == "4":
        while True:
            print("\n============| LOOPING STATEMENTS |============")
            print("1. Definition")
            print("2. For loop (sample)")
            print("3. While loop (sample)")
            print("4. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("\nA loop repeats a block of code again and again\nuntil a condition is no longer met or all items\nin a collection have been processed.")

            elif pick == "2":
                print("\n----------------------------------------")
                print("FOR LOOP: MULTIPLICATION TABLE\n")
                print('base = int(input("Enter a number: "))')
                print("for times in range(1, 11):")
                print('    print(base, "x", times, "=", base * times)')
                print("\nNow you try it!")
                try:
                    base = int(input("Enter a number: "))
                    for times in range(1, 11):
                        print(base, "x", times, "=", base * times)
                except ValueError:
                    print("That is not a whole number.")
                print("----------------------------------------")

            elif pick == "3":
                print("\n----------------------------------------")
                print("WHILE LOOP: Pera ko\n")
                print("count = 7")
                print("while count > 0:")
                print("    print(count)")
                print("    count -= 1")
                print('print("Ubos na!")')
                print("\nOUTPUT:")
                print("7\n6\n5\n4\n3\n2\n1\nUbos na!")
                print("----------------------------------------")

            elif pick == "4":
                break
            else:
                print("Invalid choice, try again.")

    #---------------------------------------------------------
    # 5. LISTS (ARRAYS)
    #---------------------------------------------------------
    elif main_choice == "5":
        while True:
            print("\n================| LISTS |================")
            print("1. Definition")
            print("2. Sample program")
            print("3. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("\nA list (array) is an ordered collection of items\nstored under one name. Each item is reached by\nits index, which starts counting at 0.")

            elif pick == "2":
                print("\n----------------------------------------")
                print("LIST SAMPLE PROGRAM\n")
                print("#         0        1        2")
                print('AOT = ["Eren", "Mikasa", "Armin"]')
                print('AOT.append("Levi")')
                print("print(AOT[1])")
                print("print(AOT)")
                print("\nOUTPUT:")
                print("Mikasa")
                print("['Eren', 'Mikasa', 'Armin', 'Levi']")
                print("----------------------------------------")

            elif pick == "3":
                break
            else:
                print("Invalid choice, try again.")

    #---------------------------------------------------------
    # 6. DICTIONARIES
    #---------------------------------------------------------
    elif main_choice == "6":
        while True:
            print("\n==============| DICTIONARIES |==============")
            print("1. Definition")
            print("2. Sample program")
            print("3. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("\nA dictionary stores data as key:value pairs")
                print("inside curly braces { }. You look up a value")
                print("by using its key.")

            elif pick == "2":
                print("\n----------------------------------------")
                print("DICTIONARY SAMPLE PROGRAM\n")
                print("student = {")
                print('    "name": "Dhanna",')
                print('    "age": 18,')
                print('    "subjects": ["Filipino", "Arts", "English"]')
                print("}")
                print('student["age"] = 18')
                print('print(student["name"])')
                print('print(student["subjects"][1])')
                print('print(student["age"])')
                print("\nOUTPUT:")
                print("Dhanna\nArts\n18")
                print("----------------------------------------")

            elif pick == "3":
                break
            else:
                print("Invalid choice, try again.")

    #---------------------------------------------------------
    # 7. FUNCTIONS
    #---------------------------------------------------------
    elif main_choice == "7":
        while True:
            print("\n================| FUNCTIONS |================")
            print("1. Definition")
            print("2. Common list functions")
            print("3. Functions that return a value")
            print("4. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("A function is a reusable block of code that\ndoes one job and runs only when it is called.\n")

            elif pick == "2":
                print("\n----------------------------------------")
                print("insert() ---> add an item at a chosen position")
                print("append() ---> add an item at the end")
                print("remove() ---> delete an item by its value")
                print("pop()    ---> delete an item by its position")
                print("----------------------------------------")

            elif pick == "3":
                print("\n----------------------------------------")
                print("Example #1\n")
                print("def squared(n):")
                print("    return n * n")
                print("answer = squared(11)")
                print("print(answer)")
                print("\nOUTPUT:\n121")
                print("\n----------------------------------------")
                print("Example #2\n")
                print("def introduce(person, grade):")
                print('    line1 = f"Hello there, I am {person}"')
                print('    line2 = f"I am currently grade {grade}"')
                print('    return line1 + "\\n" + line2')
                print('print(introduce("Aether", 12))')
                print("\nOUTPUT:\nHello there, I am Aether\nI am currently grade 12")
                print("----------------------------------------")

            elif pick == "4":
                break
            else:
                print("Invalid choice, try again.")

    #---------------------------------------------------------
    # 8. EXIT
    #---------------------------------------------------------
    elif main_choice == "8":
        print("\nFarewell!")
        break

    else:
        print("Invalid choice, please pick a number from 1 to 8.")

else:
    print("Thank you!")
