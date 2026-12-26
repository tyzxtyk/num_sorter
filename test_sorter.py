from sorter import ALGORITHMS

def test_all_algorithms_agree():
    inputs = [[5, 3, 8, 1], [], [1], [2, 2, 1], [9, 8, 7, 6]]
    for name, fn in ALGORITHMS.items():
        for nums in inputs:
            assert fn(nums[:]) == sorted(nums), f"{name} failed on {nums}"

if __name__ == "__main__":
    test_all_algorithms_agree()
    print("all tests passed")