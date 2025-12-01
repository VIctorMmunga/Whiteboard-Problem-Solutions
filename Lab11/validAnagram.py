
def valid_anagram( s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return sorted(s) == sorted(t)
def main():
    print("Valid Anagram Tests:")
    print(valid_anagram("anagram", "nagaram"))  # True
    print(valid_anagram("rat", "car"))          # False
    print(valid_anagram("a", "a"))              # True
    print(valid_anagram("abc", "cba"))          # True
if __name__ == "__main__":
    main()