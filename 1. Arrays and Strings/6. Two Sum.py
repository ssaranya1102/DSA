
# ============================================================
# Problem: Two Sum
# Topic: Arrays and Strings
# Approach: Hash Map (Dictionary)
# ============================================================

# Description:
# Given an integer array nums and an integer target,
# return the indices of two numbers such that
# their sum equals the target.
#
# Each input has exactly one solution.
# The same element cannot be used twice.
#
# Example:
# Input:
# nums = [2, 7, 11, 15]
# target = 9
#
# Output:
# [0, 1]
#
# Explanation:
# nums[0] = 2
# nums[1] = 7
#
# 2 + 7 = 9
#
# Therefore, the indices are [0, 1].
#
# ============================================================
# Approach: Hash Map (Dictionary)
#
# Step 1: Create an empty dictionary called seen.
#         Store numbers and their indices.
#
# Step 2: Traverse the array using enumerate().
#
# Step 3: Calculate the complement:
#         complement = target - num
#
# Step 4: Check whether the complement exists in seen.
#
# Step 5: If found, return the complement's index
#         and the current index.
#
# Step 6: Otherwise, store the current number
#         and its index in the dictionary.
#
# Step 7: If no pair is found, return an empty list.
#
# ============================================================

def twoSum(nums, target):
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        # Check whether the complement was seen earlier
        if complement in seen:
            return [seen[complement], i]

        # Store the current number and its index
        seen[num] = i

    return []


# -------------------- Test Case --------------------
nums = [2, 7, 11, 15]
target = 9

result = twoSum(nums, target)

print("Input:", nums)
print("Target:", target)
print("Output:", result)

# Output:
# Input: [2, 7, 11, 15]
# Target: 9
# Output: [0, 1]

# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n) - Each element is processed once.
# Space Complexity: O(n) - Dictionary stores array elements.
# ============================================================
