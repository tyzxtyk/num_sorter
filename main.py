import sys
from sorter import ALGORITHMS
from storage import read_numbers_from_file, write_result
from db import init_db, save_run, get_runs

def main():
    args = sys.argv[1:]

    if args and args[0] == "--list":
        for name in ALGORITHMS:
            print(name)
        sys.exit(0)

    algo = "builtin"
    file_path = None
    output_path = None

    if args and args[0] == "--history":
        init_db()
        for row in get_runs():
            print(f"{row['created_at']}  {row['algorithm']:10}  {row['input']} -> {row['output']}")
        sys.exit(0)

    i = 0
    while i < len(args):
        if args[i] == "--algo":
            algo = args[i + 1]
            i += 2
        elif args[i] == "--file":
            file_path = args[i + 1]
            i += 2
        elif args[i] == "--output":
            output_path = args[i + 1]
            i += 2
        else:
            break

    if algo not in ALGORITHMS:
        print(f"Unknown algorithm: {algo}")
        print(f"Available: {', '.join(ALGORITHMS)}")
        sys.exit(1)

    if file_path:
        try:
            numbers = read_numbers_from_file(file_path)
        except (FileNotFoundError, ValueError) as e:
            print(f"Error: {e}")
            sys.exit(1)
    else:
        numbers = [int(a) for a in args[i:]]

    result = ALGORITHMS[algo](numbers)
    init_db()
    save_run(algo, numbers, result)
    output = " ".join(str(n) for n in result)

    if output_path:
        write_result(output_path, result)
        print(f"Result written to {output_path}")
    else:
        print(output)

if __name__ == "__main__":
    main()