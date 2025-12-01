def contains_duplicate(nums):
    seen = set()
    for n in nums:
        if n in seen:
            return True
        seen.add(n)
    return False
def main():
    print("Contains Duplicate Tests:")
    print(contains_duplicate([1, 2, 3, 1]))    # True
    print(contains_duplicate([1, 2, 3, 4]))    # False
    print(contains_duplicate([5, 5, 5]))       # True
    print(contains_duplicate([]))              # False
if __name__ == "__main__":
    main()