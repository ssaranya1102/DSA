
# ============================================================
# Problem: Remove Duplicates from Sorted Array II
# Topic: Arrays and Strings
# Approach: Two Pointers (In-Place)
# Problem Number: LeetCode 80
# ============================================================

# Description:
# Given a sorted integer array nums, remove duplicates
# in-place such that each unique element appears at most twice.
#
# The relative order of the elements must be maintained.
#
# Return the number of elements k after removing duplicates.
#
# The first k elements of nums should contain the valid values.
#
# Example:
# Input:
# nums = [1, 1, 1, 2, 2, 3]
#
# Output:
# k = 5
# nums[:k] = [1, 1, 2, 2, 3]
#
# Explanation:
# The number 1 appears at most twice.
# The number 2 appears at most twice.
# The number 3 appears once.
#
# ============================================================
# Approach: Two Pointers
#
# Step 1: Initialize pointer j = 0.
#         It represents the position where the next
#         valid element should be placed.
#
# Step 2: Traverse the array using a for loop.
#
# Step 3: Allow the first two elements unconditionally.
#
# Step 4: For subsequent elements, compare the current
#         number with nums[j - 2].
#
# Step 5: If the current number is different from nums[j - 2],
#         it can be added without exceeding two occurrences.
#
# Step 6: Store the number at nums[j] and increment j.
#
# Step 7: Return j as the length of the modified array.
#
# ============================================================

def removeDuplicates(nums):
    j = 0

    for num in nums:

        # Allow at most two occurrences of each number
        if j < 2 or num != nums[j - 2]:

            # Store the valid element in-place
            nums[j] = num
            j += 1

    return j


# -------------------- Test Case 1 --------------------
nums = [1, 1, 1, 2, 2, 3]

k = removeDuplicates(nums)

print("Input:", [1, 1, 1, 2, 2, 3])
print("Valid Length:", k)
print("Output:", nums[:k])

# Output:
# Input: [1, 1, 1, 2, 2, 3]
# Valid Length: 5
# Output: [1, 1, 2, 2, 3]


# -------------------- Test Case 2 --------------------
nums = [0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 3]

k = removeDuplicates(nums)

print("Input:", [0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 3])
print("Valid Length:", k)
print("Output:", nums[:k])

# Output:
# Input: [0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 3]
# Valid Length: 8
# Output: [0, 0, 1, 1, 2, 2, 3]


# -------------------- Test Case 3 --------------------
nums = [1, 1, 2, 2, 3, 3]

k = removeDuplicates(nums)

print("Input:", [1, 1, 2, 2, 3, 3])
print("Valid Length:", k)
print("Output:", nums[:k])

# Output:
# Input: [1, 1, 2, 2, 3, 3]
# Valid Length: 6
# Output: [1, 1, 2, 2, 3, 3]


# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n)
# Each element is processed once.
#
# Space Complexity: O(1)
# The array is modified in-place using a single pointer.
# ============================================================
