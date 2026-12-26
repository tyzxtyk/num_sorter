# num_sorter

Sort numbers passed on the command line. Choose a sorting algorithm with `--algo`.

## Run

    python main.py 5 3 8 1
    → 1 3 5 8

## Choose an algorithm

    python main.py --algo bubble 5 3 8 1
    → 1 3 5 8

Available algorithms: builtin, bubble, insertion, selection, merge, quick

## List algorithms

    python main.py --list

## Run tests

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    pytest