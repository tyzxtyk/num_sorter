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

## History

    Every sort run is saved to a local SQLite database (`sorts.db`, ignored by git).

    Show recent runs:

        python main.py --history

    Example output:

        2026-12-27 10:17:40  quick       4 1 -> 1 4
        2026-12-27 10:16:22  bubble      9 2 7 -> 2 7 9
        2026-12-27 10:15:03  merge       5 3 8 1 -> 1 3 5 8