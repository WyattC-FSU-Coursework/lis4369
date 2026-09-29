# IT/ICT Student Percentage - Functions
# Developer: Wyatt Campbell


def get_requirements():
    print("IT/ICT Student Percentage\n")
    print("Program Requirements:")
    print("1. Find number of IT/ICT students in class.")
    print("2. Calculate IT/ICT Student Percentage.")
    print("3. Must use float data type (to facilitate right-alignment).")
    print("4. Format, right-align numbers, and round to two decimal places.\n")


def calculate_percentages():
    print("Input:")
    it_students = float(input("Enter number of IT students: "))
    ict_students = float(input("Enter number of ICT students: "))

    total = it_students + ict_students
    it_percent = it_students / total * 100
    ict_percent = ict_students / total * 100

    print("\nOutput:")
    print("{0:<18}{1:>6.2f}".format("Total Students:", total))
    print("{0:<18}{1:>5.2f}%".format("IT Students:", it_percent))
    print("{0:<18}{1:>5.2f}%".format("ICT Students:", ict_percent))