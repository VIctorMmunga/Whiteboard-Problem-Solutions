# Name: Victor
# Date: 2025-11-29
# Lab: reverseString
# Description: Reverses a string (iterative + recursive).

def reverseIterative(text):
    result = ""
    for char in text:
        result = char + result
    return result
def reverseRecursive(text):
    if len(text) <= 1:
        return text
    return reverseRecursive(text[1:]) + text[0]
def main():
    s = input("Enter a string: ")
    print("Iterative:", reverseIterative(s))
    print("Recursive:", reverseRecursive(s))
if __name__ == "__main__":
    main()