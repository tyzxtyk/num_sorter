import sys
from sorter import ALGORITHMS

def main():
    args = sys.argv[1:]
    
    if args and args[0] == "--list":
        for name in ALGORITHMS:
            print(name)
        sys.exit(0)
    
    algo = "builtin"
    if args and args[0] == "--algo":
        if len(args) < 3:
            print("Usage: python main.py [--algo NAME] num1 num2 ...")
            sys.exit(1)
        algo = args[1]
        args = args[2:]
    if algo not in ALGORITHMS:
        print(f"Unknown algorithm: {algo}")
        print(f"Available: {', '.join(ALGORITHMS)}")
        sys.exit(1)
    numbers = [int(a) for a in args]
    result = ALGORITHMS[algo](numbers)
    print(" ".join(str(n) for n in result))

if __name__ == "__main__":
    main()