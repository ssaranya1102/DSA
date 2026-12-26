
# ============================================================
# Problem: Remove Element
# Topic: Arrays and Strings
# Approach: Two Pointers (In-Place)
# Problem Number: LeetCode 27
# ============================================================

# Description:
# Given an integer array nums and an integer val,
# remove all occurrences of val in nums in-place.
#
# The relative order of the elements may be changed.
#
# Return the number of elements k that are not equal to val.
#
# The first k elements of nums should contain the valid elements.
#
# Example:
# Input:
# nums = [3, 2, 2, 3]
# val = 3
#
# Output:
# k = 2
# nums[:k] = [2, 2]
#
# Explanation:
# Remove all occurrences of 3 from the array.
#
# Remaining elements:
# [2, 2]
#
# ============================================================
# Approach: Two Pointers
#
# Step 1: Initialize pointer j = 0.
#         It represents the position where the next
#         valid element should be placed.
#
# Step 2: Traverse the array using pointer i.
#
# Step 3: If nums[i] is not equal to val:
#         Copy nums[i] to nums[j].
#
# Step 4: Increment j to the next valid position.
#
# Step 5: Continue until the entire array is processed.
#
# Step 6: Return j as the number of remaining elements.
#
# ============================================================

def removeElement(nums, val):
    j = 0

    for i in range(len(nums)):

        # Keep elements that are not equal to val
        if nums[i] != val:

            # Move valid element to the next position
            nums[j] = nums[i]
            j += 1

    return j


# -------------------- Test Case 1 --------------------
nums = [3, 2, 2, 3]
val = 3

k = removeElement(nums, val)

print("Input:", [3, 2, 2, 3])
print("Value to Remove:", val)
print("Valid Length:", k)
print("Output:", nums[:k])

# Output:
# Input: [3, 2, 2, 3]
# Value to Remove: 3
# Valid Length: 2
# Output: [2, 2]


# -------------------- Test Case 2 --------------------
nums = [0, 1, 2, 2, 3, 0, 4, 2]
val = 2

k = removeElement(nums, val)

print("Input:", [0, 1, 2, 2, 3, 0, 4, 2])
print("Value to Remove:", val)
print("Valid Length:", k)
print("Output:", nums[:k])

# Output:
# Input: [0, 1, 2, 2, 3, 0, 4, 2]
# Value to Remove: 2
# Valid Length: 5
# Output: [0, 1, 3, 0, 4]


# -------------------- Test Case 3 --------------------
nums = [1, 1, 1]
val = 1

k = removeElement(nums, val)

print("Input:", [1, 1, 1])
print("Value to Remove:", val)
print("Valid Length:", k)
print("Output:", nums[:k])

# Output:
# Input: [1, 1, 1]
# Value to Remove: 1
# Valid Length: 0
# Output: []


# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n)
# Each element is traversed once.
#
# Space Complexity: O(1)
# The array is modified in-place using a single pointer.
# ============================================================
