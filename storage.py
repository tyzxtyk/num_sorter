from pathlib import Path

def read_numbers_from_file(path):
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"File not found: {path}")
    text = p.read_text()
    # accept newline, space, or comma separated numbers
    tokens = text.replace(",", " ").split()
    if not tokens:
        raise ValueError(f"No numbers found in {path}")
    numbers = []
    for t in tokens:
        try:
            numbers.append(int(t))
        except ValueError:
            raise ValueError(f"Invalid number in {path}: {t!r}")
    return numbers

def write_result(path, numbers):
    p = Path(path)
    p.write_text(" ".join(str(n) for n in numbers))