from db import init_db, save_run, get_runs

def test_save_and_get(tmp_path):
    db = tmp_path / "test.db"
    init_db(db)
    save_run("merge", [5, 3, 8], [3, 5, 8], path=db)
    runs = get_runs(path=db)
    assert len(runs) == 1
    assert runs[0]["algorithm"] == "merge"
    assert runs[0]["input"] == "5 3 8"
    assert runs[0]["output"] == "3 5 8"

def test_ordering_newest_first(tmp_path):
    db = tmp_path / "test.db"
    init_db(db)
    save_run("bubble", [2, 1], [1, 2], path=db)
    save_run("quick", [9, 4], [4, 9], path=db)
    runs = get_runs(path=db)
    assert runs[0]["algorithm"] == "quick"
    assert runs[1]["algorithm"] == "bubble"

def test_limit(tmp_path):
    db = tmp_path / "test.db"
    init_db(db)
    for i in range(5):
        save_run("builtin", [i, 0], [0, i], path=db)
    assert len(get_runs(limit=3, path=db)) == 3