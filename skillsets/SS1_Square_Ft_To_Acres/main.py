#!/usr/bin/env python3
"""module docstring goes here"""
import functions as f

"""
Note: Order of code...
1) Shebang line: #!/usr/bin/env python3
2) Module-level docstring
3) Imports
4) Code
"""


def main():
    """function docstring goes here..."""
    f.get_requirements()
    # f.user_input()
    f.calculate_sqft_to_acre()


# https://stackoverflow.com/questions/419163/what-does-if-name-main-do
# global variable, __name__, in module is entry point to program, that is, '__main__'. Otherwise, it's the name import the module by.
# Code under if block will only run if module is entry point to your program.
# It allows code in module to be importable by other modules, without executing code block beneath on import.

# In short, use 'if __name__ == "__main__"' block to prevent (certain) code from being run when the module is imported.
# Put simply, __name__ is a variable defined for each script that defines whether the script is being run as the main module or it is being run as an imported module.

# Executes main() function only if this file is executed as the main program.

if __name__ == "__main__":
    main()