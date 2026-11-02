#!/usr/bin/env python3
"""module docstring goes here"""
import functions as f


def main():
    """function docstring goes here..."""
    f.get_requirements()
    list_size = f.user_input()
    f.using_lists(list_size)


if __name__ == "__main__":
    main()