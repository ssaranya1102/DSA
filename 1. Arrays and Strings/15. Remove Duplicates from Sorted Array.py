
# ============================================================
# Problem: Remove Duplicates from Sorted Array
# Topic: Arrays and Strings
# Approach: Two Pointers (In-Place)
# Problem Number: LeetCode 26
# ============================================================

# Description:
# Given a sorted integer array nums, remove the duplicates
# in-place such that each unique element appears only once.
#
# The relative order of the elements must be maintained.
#
# Return the number of unique elements k.
#
# The first k elements of nums should contain the unique values.
#
# Example:
# Input:
# nums = [1, 1, 2, 2, 3]
#
# Output:
# k = 3
# nums[:k] = [1, 2, 3]
#
# Explanation:
# The array contains the unique elements 1, 2, and 3.
# Duplicates are overwritten in-place.
#
# ============================================================
# Approach: Two Pointers
#
# Step 1: If the array is empty, return 0.
#
# Step 2: Initialize pointer j = 0.
#         It represents the position of the last unique element.
#
# Step 3: Start traversing the array from index 1.
#
# Step 4: Compare nums[i] with nums[j].
#
# Step 5: If they are different:
#         Increment j.
#         Copy nums[i] to nums[j].
#
# Step 6: Continue until the entire array is processed.
#
# Step 7: Return j + 1 as the number of unique elements.
#
# ============================================================

def removeDuplicates(nums):
    if not nums:
        return 0

    j = 0

    for i in range(1, len(nums)):

        # Check whether the current element is unique
        if nums[i] != nums[j]:

            # Move to the next unique position
            j += 1

            # Store the unique element
            nums[j] = nums[i]

    return j + 1


# -------------------- Test Case 1 --------------------
nums = [1, 1, 2, 2, 3]

k = removeDuplicates(nums)

print("Input:", [1, 1, 2, 2, 3])
print("Unique Count:", k)
print("Unique Elements:", nums[:k])

# Output:
# Input: [1, 1, 2, 2, 3]
# Unique Count: 3
# Unique Elements: [1, 2, 3]


# -------------------- Test Case 2 --------------------
nums = [1, 1, 1, 1]

k = removeDuplicates(nums)

print("Input:", [1, 1, 1, 1])
print("Unique Count:", k)
print("Unique Elements:", nums[:k])

# Output:
# Input: [1, 1, 1, 1]
# Unique Count: 1
# Unique Elements: [1]


# -------------------- Test Case 3 --------------------
nums = [1, 2, 3, 4, 5]

k = removeDuplicates(nums)

print("Input:", [1, 2, 3, 4, 5])
print("Unique Count:", k)
print("Unique Elements:", nums[:k])

# Output:
# Input: [1, 2, 3, 4, 5]
# Unique Count: 5
# Unique Elements: [1, 2, 3, 4, 5]


# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n)
# Each element is traversed once.
#
# Space Complexity: O(1)
# The array is modified in-place using two pointers.
# ============================================================
