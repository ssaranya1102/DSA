
# ============================================================
# Problem: Reverse Vowels of a String
# Topic: Arrays and Strings
# Approach: Two Pointers
# ============================================================

# Description:
# Given a string s, reverse only the vowels in the string
# while keeping all other characters in their original positions.
#
# Vowels include:
# 'a', 'e', 'i', 'o', 'u'
# 'A', 'E', 'I', 'O', 'U'
#
# Example:
# Input:
# s = "IceCreAm"
#
# Output:
# "AceCreIm"
#
# Explanation:
# Original vowels: I, e, e, A
# Reversed vowels: A, e, e, I
#
# Only the vowels are reversed.
# All consonants remain in their original positions.
#
# ============================================================
# Approach: Two Pointers
#
# Step 1: Convert the string into a list of characters.
#
# Step 2: Initialize two pointers:
#         left  -> beginning of the string
#         right -> end of the string
#
# Step 3: Move the left pointer until it finds a vowel.
#
# Step 4: Move the right pointer until it finds a vowel.
#
# Step 5: Swap the vowels found by both pointers.
#
# Step 6: Move both pointers inward and repeat.
#
# Step 7: Convert the character list back into a string.
#
# ============================================================

def reverseVowels(s):
    vowels = "aeiouAEIOU"
    chars = list(s)

    left = 0
    right = len(chars) - 1

    while left < right:

        # Move left pointer to the next vowel
        if chars[left] not in vowels:
            left += 1

        # Move right pointer to the previous vowel
        elif chars[right] not in vowels:
            right -= 1

        # Swap the vowels
        else:
            chars[left], chars[right] = chars[right], chars[left]
            left += 1
            right -= 1

    return "".join(chars)


# -------------------- Test Case --------------------
s = "IceCreAm"

result = reverseVowels(s)

print("Input:", s)
print("Output:", result)

# Output:
# Input: IceCreAm
# Output: AceCreIm

# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n) - Two pointers traverse the string.
# Space Complexity: O(n) - Character list stores the string.
# ============================================================
