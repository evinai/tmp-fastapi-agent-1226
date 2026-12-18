import math
import sys


def generate_awesome_name(name: str) -> str:
    # Split in two: first half lowercase, second half uppercase
    middle_index = math.ceil(len(name) / 2)
    first_part = name[:middle_index].lower()
    second_part = name[middle_index:].upper()
    return first_part + second_part


if __name__ == "__main__":
    # The name is the last command line argument
    name = sys.argv[-1]
    print(generate_awesome_name(name))
