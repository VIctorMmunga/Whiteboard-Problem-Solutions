
from typing import List 
def top_k_frequent( nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        arr = []
        for num, cnt in count.items():
            arr.append([cnt, num])
        arr.sort()
        res = []
        while len(res) < k:
            res.append(arr.pop()[1])
        return res
def main():
    print("Top K Frequent Tests:")
    print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))   # [1, 2]
    print(top_k_frequent([1], 1))                 # [1]
    print(top_k_frequent([4, 4, 4, 5, 5, 6], 1))   # [4]
    print(top_k_frequent([7, 7, 8, 8, 8], 2))      # [8, 7]
if __name__ == "__main__":
    main()