# ============================================================
# Problem: Product of Array Except Self
# Topic: Arrays and Strings
# Approach: Prefix Product and Suffix Product
# ============================================================

# Description:
# Given an integer array nums, return an array answer such that
# answer[i] is equal to the product of all elements of nums
# except nums[i].
#
# Do not use division.
#
# Example:
# Input:
# nums = [1, 2, 3, 4]
#
# Output:
# [24, 12, 8, 6]
#
# Explanation:
# Index 0: 2 * 3 * 4 = 24
# Index 1: 1 * 3 * 4 = 12
# Index 2: 1 * 2 * 4 = 8
# Index 3: 1 * 2 * 3 = 6
#
# ============================================================
# Approach:
#
# Step 1: Prefix Product (Left to Right)
# Store the product of all elements to the left of each index.
#
# Step 2: Suffix Product (Right to Left)
# Multiply the existing answer by the product of all elements
# to the right of each index.
#
# ============================================================


def product_except_self(nums):
    n = len(nums)
    answer = [1] * n

    # Step 1: Calculate Prefix Products
    prefix = 1

    for i in range(n):
        answer[i] = prefix
        prefix *= nums[i]

    # Step 2: Calculate Suffix Products
    suffix = 1

    for i in range(n - 1, -1, -1):
        answer[i] *= suffix
        suffix *= nums[i]

    return answer


# -------------------- Test Case --------------------

nums = [1, 2, 3, 4]

result = product_except_self(nums)

print("Input:", nums)
print("Output:", result)

# Output:
# Input: [1, 2, 3, 4]
# Output: [24, 12, 8, 6]


# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n) - Two traversals of the array.
# Space Complexity: O(1) - Auxiliary space excluding output.
# ============================================================
