
# ============================================================
# Problem: First Missing Positive
# Topic: Arrays and Strings
# Approach: Hash Set
# Problem Number: LeetCode 41
# ============================================================

# Description:
# Given an unsorted integer array nums, find the smallest
# missing positive integer.
#
# A positive integer is a number greater than zero.
#
# Example 1:
# Input:
# nums = [3, 4, -1, 1]
#
# Output:
# 2
#
# Explanation:
# Positive numbers present: 1, 3, 4
#
# The smallest missing positive integer is 2.
#
# Example 2:
# Input:
# nums = [1, 2, 0]
#
# Output:
# 3
#
# Explanation:
# Positive numbers present: 1, 2
#
# The smallest missing positive integer is 3.
#
# ============================================================
# Approach: Hash Set
#
# Step 1: Store all array elements in a set.
#         This allows fast membership checking.
#
# Step 2: Initialize smallest = 1.
#
# Step 3: Check whether smallest exists in the set.
#
# Step 4: If it exists, increment smallest.
#
# Step 5: Continue until a missing positive integer is found.
#
# Step 6: Return smallest.
#
# ============================================================

def firstMissingPositive(nums):
    num_set = set(nums)

    smallest = 1

    # Find the smallest positive integer not in the set
    while smallest in num_set:
        smallest += 1

    return smallest


# -------------------- Test Case 1 --------------------
nums = [3, 4, -1, 1]

result = firstMissingPositive(nums)

print("Input:", nums)
print("Output:", result)

# Output:
# Input: [3, 4, -1, 1]
# Output: 2


# -------------------- Test Case 2 --------------------
nums = [1, 2, 0]

result = firstMissingPositive(nums)

print("Input:", nums)
print("Output:", result)

# Output:
# Input: [1, 2, 0]
# Output: 3


# -------------------- Test Case 3 --------------------
nums = [7, 8, 9, 11, 12]

result = firstMissingPositive(nums)

print("Input:", nums)
print("Output:", result)

# Output:
# Input: [7, 8, 9, 11, 12]
# Output: 1


# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n)
# Creating the set takes O(n).
# Checking consecutive positive integers takes O(n)
# in the worst case.
#
# Space Complexity: O(n)
# The set stores the array elements.
# ============================================================
