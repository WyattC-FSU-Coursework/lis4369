"""
Differences between lists and arrays:
List:
- Heterogeneous (can store values of different data types)
- No need to import module/library to declare a list (e.g., array module or numpy library)
- Cannot perform arithmetic operations
- Consumes more memory

Array:
- Homogenous(can *only* store values of same data type)
- Must import module/library to declare an array (e.g., array module or numpy library)
- Can perform arithmetic operations
- Consumes less memory

Note: Python lists are easy to use in python. Arrays are typically used for data analysis.
"""


def get_requirements():
    """function prints program requirements"""
    print("Python Lists")
    print("Developer: Wyatt Campbell")
    print("\nProgram Requirements:\n"
          + "1. Lists (Python data structure): mutable, ordered sequence of elements.\n"
          + "2. Lists are mutable/changeable--that is, can insert, update, delete.\n"
          + '3. Create list - using square brackets [list]: my_list = ["cherries", "apples", "bananas", "oranges"].\n'
          + "4. Create a program that mirrors the following IPO (input/process/output) format.\n"
          + "Note: user enters number of requested list elements, dynamically rendered below (that is, number of elements can change each run).\n")

# IPO: Input > Process > Output


def user_input():
    """function to get user input"""
    # initialize variables and list
    num = 0

    # Input: get user data (no data validation!)
    print("Input:")
    num = int(input("Enter number of list elements: "))
    return num


print()  # print blank line


def using_lists(num):
    """function to get user input"""
    # Process:
    my_list = []  # create empty list

    # range(stop)
    # stop: Number of integers (whole numbers) to generate,
    # starting from zero; e.g., range(3) == [0, 1, 2] (zero-based!)
    for i in range(num):  # run loop num times (0 to num, exclusive)
        # prompt user for list element
        my_element = input('Please enter list element ' + str(i + 1) + ": ")
        my_list.append(my_element)  # append each element to end of list

# Output:
    print("\nOutput:")
    print("Print my_list:")
    print(my_list)

    # # For demo only. Note: list indexes same as arrays
    # # get index of 'cherries'
    # my_index = my_list.index('cherries')
    # print("\nIndex of 1st element (cherries):")
    # print(my_index)

    elem = input("\nPlease enter list element: ")
    pos = int(
        input("Please enter list *index* position (note: must convert to int): "))

    print("\nInsert element into specific position in my_list")
    my_list.insert(pos, elem)    # Note: pos 1 inserts item into 2nd element
    print(my_list)

    print("\nCount number of elements in list: ")
    # also works for strings, tuples, dict objects
    print(len(my_list))

    print("\nSort elements in list alphabetically: ")
    my_list.sort()     # sort alphabetically
    print(my_list)

    print("\nReverse list: ")
    my_list.reverse()     # reverse list
    print(my_list)

    print("\nRemove last list element: ")
    my_list.pop()  # delete last element (LIFO)
    print(my_list)

    print("\nDelete second element from list by *index* (note: 1=2nd element): ")
    # pops element at index specified
    # my_list.pop(1)
    # or...
    del my_list[1]
    print(my_list)

    print("\nDelete element from list by *value* (cherries): ")
    my_list.remove('cherries')
    print(my_list)

    print("\nDelete all elements from list: ")
    my_list.clear()          # delete all elements
    print(my_list)

    # or...
    # print("\nDelete all elements from list (using slicing): ")
    # del my_list[:]          # delete all elements using slicing
    # print(my_list)