"""module docstring goes here"""


def get_requirements():
    """function prints program requirements"""
    print("Using Dictionaries")
    print("\nProgram Requirements:\n"
          + "1. Create empty dictionary.\n"
          + "2. Get user first name, last name, degree, major, and GPA.\n"
          + "3. Add user data to dictionary, using key names.\n"
          + "4. Print dictionary, (key, value) pairs, keys, and values.\n"
          + "5. Print values using keys and get() function.\n"
          + "6. Remove items using popitem() and pop(), then clear dictionary.\n")


def using_dictionaries():
    """function displays dictionary output"""
    # initialize variables and dictionary
    v_fname = ""
    v_lname = ""
    v_degree = ""
    v_major = ""
    v_gpa = 0.0
    my_dictionary = {}  # create empty dictionary

    # IPO: Input > Process > Output
    # get user data
    print("Input:")
    # Note: v_ indicates variable, differentiates from key name
    v_fname = input("First Name: ")
    v_lname = input("Last Name: ")
    v_degree = input("Degree: ")
    v_major = input("Major (IT or ICT): ")
    v_gpa = float(input("GPA: "))

    print()

    # Process (note: key names)
    my_dictionary['fname'] = v_fname
    my_dictionary['lname'] = v_lname
    my_dictionary['degree'] = v_degree
    my_dictionary['major'] = v_major
    my_dictionary['gpa'] = v_gpa

    # Output:
    print("\nOutput:")
    print("Print my_dictionary:")
    print(my_dictionary)

    print("\nReturn view of dictionary's (key, value) pair, built-in function:")
    print(my_dictionary.items())

    print("\nReturn view object of all keys, built-in function:")
    print(my_dictionary.keys())

    print("\nReturn view object of all values in dictionary, built-in function:")
    print(my_dictionary.values())

    print("\nPrint only first and last names, using keys:")
    print(my_dictionary['fname'], my_dictionary['lname'])

    # get() function returns value of key
    print("\nPrint only first and last names, using get() function:")
    print(my_dictionary.get("fname"), my_dictionary.get("lname"))

    print("\nCount number of items (key:value pairs) in dictionary:")
    # also works for strings, tuples, list elements
    print(len(my_dictionary))

    print("\nRemove last dictionary item (popitem): ")
    my_dictionary.popitem()  # delete last item
    print(my_dictionary)

    print("\nDelete major from dictionary, using key: ")
    # pops item using specified key
    my_dictionary.pop("major")
    # or...
    # del my_dictionary["major"]
    print(my_dictionary)

    print("\nReturn object type: ")
    print(type(my_dictionary))

    print("\nDelete all items from list: ")
    my_dictionary.clear()  # delete all items
    print(my_dictionary)  # Note: here, my_dictionary still exists

    # different from...
    # delete entire dictionary object (no longer exists)
    del my_dictionary
    # print(my_dictionary)  # UnboundLocalError: local variable 'my_dictionary'