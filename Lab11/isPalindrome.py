# Name: Victor
# Date: 2025-11-29
# Lab: isPalindrome
# Description: Checks if a string is a palindrome (iterative + recursive).

def isPalindromeIterative(text):
    left = 0
    right = len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True
def isPalindromeRecursive(text):
    if len(text) <= 1:
        return True
    if text[0] != text[-1]:
          return False
    return isPalindromeRecursive(text[1:-1])
def main():
    s = input("Enter a string: ")
    print("Iterative:", isPalindromeIterative(s))
    print("Recursive:", isPalindromeRecursive(s))
if __name__ == "__main__":
    main()