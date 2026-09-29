"""Defines two functions:

1. get_requirements()
2. calculate_mpg()
"""


def get_requirements():
    """Accepts 0 args. Displays program requirements."""
    print("Developer: Wyatt Campbell")
    print("Miles Per Gallon")
    print(
        "\nProgram Requirements:\n"
        + "1. Convert MPG.\n"
        + "2. Must use float data type for user input and calculation.\n"
        + "3. Format and round conversion to two decimal places.\n"
    )


def calculate_mpg():
    """Accepts 0 args. Calculates miles per gallon with division by zero validation."""
    miles = 0.0
    gallons = 0.0
    mpg = 0.0

    print("Input:")
    miles = float(input("Enter miles driven: "))

    # Division-by-zero guard with looping mechanism
    gallons = float(input("Enter gallons of fuel used: "))
    while gallons <= 0:
        print("\nGallons used must be greater than zero. Please try again.")
        gallons = float(input("Enter gallons of fuel used: "))

    # Calculate MPG
    mpg = miles / gallons

    print("\nOutput:")
    print(
        "{0:,.2f} {1} {2:,.2f} {3} {4:,.2f} {5}".format(
            miles,
            "miles driven and",
            gallons,
            "gallons used =",
            mpg,
            "mpg",
        )
    )