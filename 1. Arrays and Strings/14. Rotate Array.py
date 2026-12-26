
# ============================================================
# Problem: Rotate Array
# Topic: Arrays and Strings
# Approach: Three Reversals
# Problem Number: LeetCode 189
# ============================================================

# Description:
# Given an integer array nums, rotate the array to the right
# by k steps, where k is a non-negative integer.
#
# Example:
# Input:
# nums = [1, 2, 3, 4, 5, 6, 7]
# k = 3
#
# Output:
# [5, 6, 7, 1, 2, 3, 4]
#
# Explanation:
# Rotate the array to the right by 3 positions.
#
# Original Array:
# [1, 2, 3, 4, 5, 6, 7]
#
# After Rotation:
# [5, 6, 7, 1, 2, 3, 4]
#
# ============================================================
# Approach: Three Reversals
#
# Step 1: Calculate the array length n.
#
# Step 2: Calculate k = k % n.
#         This handles rotations greater than the array length.
#
# Step 3: Reverse the entire array.
#
# Step 4: Reverse the first k elements.
#
# Step 5: Reverse the remaining n-k elements.
#
# Step 6: Return the rotated array.
#
# ============================================================

def rotate(nums, k):
    n = len(nums)
    k = k % n

    # Step 1: Reverse the entire array
    nums.reverse()

    # Step 2: Reverse the first k elements
    nums[:k] = reversed(nums[:k])

    # Step 3: Reverse the remaining elements
    nums[k:] = reversed(nums[k:])

    return nums


# -------------------- Test Case 1 --------------------
nums = [1, 2, 3, 4, 5, 6, 7]
k = 3

result = rotate(nums, k)

print("Input:", [1, 2, 3, 4, 5, 6, 7])
print("Rotation:", k)
print("Output:", result)

# Output:
# Input: [1, 2, 3, 4, 5, 6, 7]
# Rotation: 3
# Output: [5, 6, 7, 1, 2, 3, 4]


# -------------------- Test Case 2 --------------------
nums = [-1, -100, 3, 99]
k = 2

result = rotate(nums, k)

print("Input:", [-1, -100, 3, 99])
print("Rotation:", k)
print("Output:", result)

# Output:
# Input: [-1, -100, 3, 99]
# Rotation: 2
# Output: [3, 99, -1, -100]


# -------------------- Test Case 3 --------------------
nums = [1, 2, 3]
k = 5

result = rotate(nums, k)

print("Input:", [1, 2, 3])
print("Rotation:", k)
print("Output:", result)

# Output:
# Input: [1, 2, 3]
# Rotation: 5
# Output: [2, 3, 1]


# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n)
# The array is reversed three times, taking linear time.
#
# Space Complexity: O(n) in Python for slice operations.
# The reversed slices create temporary objects.
# ============================================================
