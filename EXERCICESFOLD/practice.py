# 1) Sum of Squares of Even Numbers
# 1) Sum of Squares of Even Numbers
# def sumSquaresEven(numbers):
#     total = 0
#     for num in numbers:
#         if num % 2 == 0:
#             total += num ** 2
#     return total

# # Examples
# # print(sumSquaresEven([1, 2, 3, 4]))  # 20
# # print(sumSquaresEven([5, 7, 9]))     # 0

# # -----------------------------------

# # 2) Mirror Letters (triple letters if neighbor is the same)
# def mirrorNeighbors(s):
#     s = s.lower()
#     result = ""
#     for i in range(len(s)-1):
#         result += s[i]
#         #if i < len(s) - 1 and s[i] == s[i + 1]:
#         if s[i]== s[i+1]
#             result += s[i] * 2 
#     return result

# # Examples
# # print(mirrorNeighbors("Mississippi"))  # missssissssippi
#  print(mirrorNeighbors("Bookkeeper"))   

# # -----------------------------------

# # 3) Most Frequent Pair
# def mostFrequentPair(numbers):
#     if len(numbers) < 2:
#         return None
#     freq = {}
#     for i in range(len(numbers) - 1):
#         pair = (numbers[i], numbers[i + 1])
#         if pair in freq:
#             freq[pair] += 1
#         else:
#             freq[pair] = 1
#     # Find pair with max frequency
#     max_pair = max(freq, key=freq.get)
#     return max_pair

# # Examples
# # print(mostFrequentPair([1,2,2,3,2,2,3])) # (2,2)
# # print(mostFrequentPair([5,5,6,5,5,6,6,6])) # (6,6)

# # -----------------------------------

# # 4) Reverse Vowels in Words
# def reverseWordsVowels(s):
#     vowels = "aeiouAEIOU"
#     words = s.split()
#     new_words = []
#     for word in words:
#         letters = list(word)
#         # Collect vowels
#         v = [c for c in letters if c in vowels]
#         # Reverse vowels
#         v = v[::-1]
#         idx = 0
#         for i in range(len(letters)):
#             if letters[i] in vowels:
#                 letters[i] = v[idx]
#                 idx += 1
#         new_words.append("".join(letters))
#     return " ".join(new_words)

# # Examples
# # print(reverseWordsVowels("Hello World"))  # Holle World
# # print(reverseWordsVowels("Python"))       # Python

# # -----------------------------------

# # 5) Custom Fibonacci
# def customFib(n, a, b):
#     if n == 0:
#         return a
#     if n == 1:
#         return b
#     for _ in range(2, n + 1):
#         a, b = b, a + b
#     return b

# # Examples
# # print(customFib(0, 3, 5))  # 3
# # print(customFib(1, 3, 5))  # 5
# # print(customFib(5, 1, 2))  # 13

# # -----------------------------------

# # 6) Rolling Average
# def rollingAverage(numbers, k):
#     result = []
#     if k > len(numbers):
#         return result
#     for i in range(len(numbers) - k + 1):
#         window = numbers[i:i+k]
#         avg = sum(window) / k
#         result.append(avg)
#     return result

# # Examples
# # print(rollingAverage([1,2,3,4,5], 3))  # [2.0, 3.0, 4.0]
# # print(rollingAverage([5,10,15], 2))    # [7.5, 12.5]

# def CountEvenPairs(nums):
#     count=0
#     for i in range(len(nums)-1):
#           for j in range(i+1,len(nums)):
#               if nums[i] + nums[j] % 2==0:
#                   count+=1
#     return count

# def repeatTwins(s):
#     s.lower()
#     result=""
#     for i in range(len(s)-1):
#         result += s[i]
#         if  s[i] == s[i+1]:
#             result += s[i]
#     return result

    
# print(repeatTwins("ApplE"))
# def wordCount(s):
#     for p in ". , ! ?":
#         s= s.replace(p, )

# def countGreater(numbers,  x):
#     count=0
#     for n in numbers:
#         if n > x:
#             count+=1
#     return
def main():
    # Create the entire GUI program
    program = WhackAMole()

    # Start the GUI event loop
    program.window.mainloop()

class WhackAMole:

    def __init__(self):
        self.window = tk.Tk()
        self.mole_frame, self.status_frame = self.create_frames()

    def create_frames(self):
        mole_frame = tk.Frame(self.window, bg='red', width=300, height=300)
        mole_frame.grid(row=1, column=1)

        status_frame = tk.Frame(self.window, bg='green', width=100, height=300)
        status_frame.grid(row=1, column=2)

        return mole_frame, status_frame

if __name__ == "__main__":
    main()