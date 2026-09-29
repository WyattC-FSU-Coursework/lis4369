"""Defines two functions:

1. get_requirements()
2. calculate_percentages()
"""


def get_requirements():
    """Accepts 0 args. Displays program requirements."""
    print("Developer: Wyatt Campbell")
    print("IT/ICT Student Percentage")
    print(
        "\nProgram Requirements:\n"
        + "1. Find number of IT/ICT students in class.\n"
        + "2. Calculate IT/ICT Student Percentage.\n"
        + "3. Must use float data type (to facilitate right-alignment).\n"
        + "4. Format, right-align numbers, and round to two decimal places.\n"
    )


def calculate_percentages():
    """Accepts 0 args. Calculates IT/ICT student percentages with right-alignment and division by zero protection."""
    it_students = 0.0
    ict_students = 0.0
    total_students = 0.0
    it_percent = 0.0
    ict_percent = 0.0

    print("Input:")
    it_students = float(input("Enter number of IT students: "))
    ict_students = float(input("Enter number of ICT students: "))

    total_students = it_students + ict_students

    # Guard against division by zero if both inputs are 0
    while total_students <= 0:
        print("\nTotal students must be greater than zero. Please re-enter student counts.")
        it_students = float(input("Enter number of IT students: "))
        ict_students = float(input("Enter number of ICT students: "))
        total_students = it_students + ict_students

    # Calculate percentages
    it_percent = (it_students / total_students) * 100
    ict_percent = (ict_students / total_students) * 100

    print("\nOutput:")
    # Using format specification for right-alignment
    print("{0:<16} {1:>10.2f}".format("Total Students:", total_students))
    print("{0:<16} {1:>9.2f}%".format("IT Students:", it_percent))
    print("{0:<16} {1:>9.2f}%".format("ICT Students:", ict_percent))