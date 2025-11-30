# Name: Victor
# Date: 2025-11-29
# Lab: fizzBuzz
# Description: Solves FizzBuzz using modulus and dictionary approaches.

def fizzBuzzModulus(n):
    result = []
    for i in range(1, n + 1):
        output = ""
        if i % 3 == 0:
            output += "Fizz"
        if i % 5 == 0:
            output += "Buzz"
        if i % 7 == 0:
            output += "Bazz"
        if output == "":
            output = str(i)
        result.append(output)
    return result
def fizzBuzzDict(n):
    result = []
    rules = {3: "Fizz", 5: "Buzz", 7: "Bazz"}
    for i in range(1, n + 1):
        output = ""
        for key in rules:
            if i % key == 0:
                output += rules[key]
        if output == "":
            output = str(i)
        result.append(output)
    return result
def main():
    n = int(input("Enter a number: "))
    print("Modulus version:", fizzBuzzModulus(n))
    print("Dictionary version:", fizzBuzzDict(n))
if __name__ == "__main__":
    main()