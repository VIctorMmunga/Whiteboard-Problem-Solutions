# Name: Victor
# Date: 2025-11-29
# Lab: twoSum
# Description: Demonstrates four ways of solving the Two Sum problem.

def twoSumLoops(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return None
def twoSumDict(nums, target):
    seen = {}  # value: index
    for i, num in enumerate(nums):
        diff = target - num
        if diff in seen:
            return [seen[diff], i]
        seen[num] = i
    return None
def twoSumLoopsAll(nums, target):
    results = []
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                results.append([i, j])
    return results
def twoSumDictAll(nums, target):
    seen = {}  
    results = []
    for i, num in enumerate(nums):
        diff = target - num
        if diff in seen:
            for idx in seen[diff]:
                results.append([idx, i])
        if num not in seen:
            seen[num] = []
        seen[num].append(i)
    return results
def main():
    nums = [2, 7, 11, 15, 7, 2]
    target = 9
    print("twoSumLoops:", twoSumLoops(nums, target))
    print("twoSumDict:", twoSumDict(nums, target))
    print("twoSumLoopsAll:", twoSumLoopsAll(nums, target))
    print("twoSumDictAll:", twoSumDictAll(nums, target))
if __name__ == "__main__":
    main()