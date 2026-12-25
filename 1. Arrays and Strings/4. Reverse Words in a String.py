
# ============================================================
# Problem: Reverse Words in a String
# Topic: Arrays and Strings
# Approach: Split, Reverse, and Join
# ============================================================

# Description:
# Given a string s, reverse the order of the words.
#
# Words are separated by spaces.
# Remove extra spaces at the beginning, end, and between words.
#
# Example:
# Input:
# s = "  hello   world  "
#
# Output:
# "world hello"
#
# Explanation:
# Step 1: Split the string into words.
#         ["hello", "world"]
#
# Step 2: Reverse the word order.
#         ["world", "hello"]
#
# Step 3: Join the words using a single space.
#         "world hello"
#
# ============================================================
# Approach:
#
# 1. Use split() to separate words and remove extra spaces.
# 2. Use reverse() to reverse the list of words.
# 3. Use join() to combine the words into a string.
#
# ============================================================

def reverseWords(s):
    words = s.split()
    words.reverse()
    return " ".join(words)


# -------------------- Test Case --------------------
s = "  hello   world  "

result = reverseWords(s)

print("Input:", repr(s))
print("Output:", result)

# Output:
# Input: '  hello   world  '
# Output: world hello

# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n) - Splitting, reversing, and joining.
# Space Complexity: O(n) - Stores the list of words and result.
# ============================================================
