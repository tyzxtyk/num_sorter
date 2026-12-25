import sys
from sorter import sort_numbers

def main():
    args = sys.argv[1:]
    numbers = [int(a) for a in args]
    result = sort_numbers(numbers)
    print(" ".join(str(n) for n in result))

if __name__ == "__main__":
    main()