#!/usr/bin/env python3
import math


def get_requirements():
    print("Sphere Volume Program\n")
# display operational messages
    print("Program Requirements:\n"
          + "1. Program calculates sphere volume in liquid U.S. gallons from user-entered diameter value in inches, \nand rounds to two decimal places.\n"
          + "2. Must use Python\'s *built-in* PI and pow() capabilities.\n"
          + "3. Program checks for non-integers and non-numeric values.\n"
          + "4. Program continues to prompt for user entry until no longer requested, prompt accepts upper or lower case letters.\n")


def sphere_volume():
    # initialize variables
    diameter = 0
    volume = 0.0
    gallons = 0.0
    choice = ' '  # initialize to space character

    # IPO: Input > Process > Output
    # get user data
    print("Input:")

    choice = input(
        "Do you want to calculate a sphere volume (y or n)? ").lower()

    # Process and Output:
    print("\nOutput:")

    # Built-in Exceptions: https://docs.python.org/3/library/exceptions.html
    """ TypeError vs ValueError:
    Passing arguments of wrong type (e.g., passing a list when an int is expected) results in a TypeError,
    but, passing arguments with wrong value (e.g., a number outside expected boundaries) results in a ValueError.
    Below, ValueError exception testing is used below to test for *any* non-integer value.
    """

    while (choice[0] == 'y'):
        diameter = input("Please enter diameter in inches (integers only): ")
        test = True
        while (test == True):
            try:
                # check formula here: https://www.handymath.com/cgi-bin/sphere2.cgi?submit=Entry

                # test for integer value, if not ValueError!
                diameter = int(diameter)

                # Below, *must* use floating point values, otherwise, integer division (i.e., incorrect result)!
                # Sphere volume formula: V=4/3*PI*(r*r*r)  (returns cubic inches)
                volume = (4.0 / 3.0) * math.pi * math.pow(diameter / 2.0, 3)
                gallons = volume / 231  # convert cubic inches into gallons
                print("\nSphere volume: {0:,.2f} liquid U.S. gallons\n".format(gallons))
                test = False

            except ValueError:
                print("\nNot valid integer!")
                diameter = input("Please enter diameter in inches: ")
                continue

        choice = input(
            "Do you want to calculate another sphere volume? ").lower()

    print("\nThank you for using our Sphere Volume Calculator!")