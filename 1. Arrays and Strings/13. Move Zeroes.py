
# ============================================================
# Problem: Move Zeroes
# Topic: Arrays and Strings
# Approach: Two Pointers (In-Place)
# Problem Number: LeetCode 283
# ============================================================

# Description:
# Given an integer array nums, move all zeroes to the end
# of the array while maintaining the relative order of
# the non-zero elements.
#
# The operation must be performed in-place.
#
# Example:
# Input:
# nums = [0, 1, 0, 3, 12]
#
# Output:
# [1, 3, 12, 0, 0]
#
# Explanation:
# Move all non-zero elements to the beginning of the array
# while maintaining their original order.
#
# Then all zeroes will automatically be placed at the end.
#
# ============================================================
# Approach: Two Pointers
#
# Step 1: Initialize pointer j = 0.
#         It represents the position where the next
#         non-zero element should be placed.
#
# Step 2: Traverse the array using pointer i.
#
# Step 3: If nums[i] is non-zero:
#         Swap nums[i] with nums[j].
#
# Step 4: Increment j to the next position.
#
# Step 5: Continue until the entire array is processed.
#
# Step 6: Return the modified array.
#
# ============================================================

def moveZeroes(nums):
    j = 0

    for i in range(len(nums)):

        # Move non-zero elements to the front
        if nums[i] != 0:
            nums[j], nums[i] = nums[i], nums[j]
            j += 1

    return nums


# -------------------- Test Case 1 --------------------
nums = [0, 1, 0, 3, 12]

result = moveZeroes(nums)

print("Input:", [0, 1, 0, 3, 12])
print("Output:", result)

# Output:
# Input: [0, 1, 0, 3, 12]
# Output: [1, 3, 12, 0, 0]


# -------------------- Test Case 2 --------------------
nums = [0, 0, 1]

result = moveZeroes(nums)

print("Input:", [0, 0, 1])
print("Output:", result)

# Output:
# Input: [0, 0, 1]
# Output: [1, 0, 0]


# -------------------- Test Case 3 --------------------
nums = [1, 2, 3]

result = moveZeroes(nums)

print("Input:", [1, 2, 3])
print("Output:", result)

# Output:
# Input: [1, 2, 3]
# Output: [1, 2, 3]


# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n)
# Each array element is processed once.
#
# Space Complexity: O(1)
# The array is modified in-place using two pointers.
# ============================================================
