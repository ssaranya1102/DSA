
# ============================================================
# Problem: Longest Consecutive Sequence
# Topic: Arrays
# Approach: Sorting
# ============================================================

# Description:
# Given an unsorted integer array nums, find the length
# of the longest consecutive elements sequence.
#
# A consecutive sequence contains numbers that follow
# each other without gaps.
#
# The sequence does not need to appear in the original
# array order.
#
# Example:
# Input:
# nums = [100, 4, 200, 1, 3, 2]
#
# Output:
# 4
#
# Explanation:
# The longest consecutive sequence is [1, 2, 3, 4].
#
# Length = 4.
#
# ============================================================
# Approach: Sorting
#
# Step 1: If the array is empty, return 0.
#
# Step 2: Sort the array in ascending order.
#
# Step 3: Initialize longest and current to 1.
#
# Step 4: Traverse the array starting from the second element.
#
# Step 5: If the current number is a duplicate,
#         skip it.
#
# Step 6: If the current number is exactly one greater
#         than the previous number, increment current.
#
# Step 7: Otherwise, reset current to 1.
#
# Step 8: Update longest with the maximum value
#         between longest and current.
#
# Step 9: Return longest after completing the loop.
#
# ============================================================

def longestConsecutive(nums):
    if not nums:
        return 0

    # Sort the array in ascending order
    nums.sort()

    longest = 1
    current = 1

    for i in range(1, len(nums)):

        # Skip duplicate elements
        if nums[i] == nums[i - 1]:
            continue

        # Check whether the numbers are consecutive
        if nums[i] == nums[i - 1] + 1:
            current += 1
        else:
            # Reset sequence length
            current = 1

        # Update longest consecutive sequence
        longest = max(longest, current)

    return longest


# -------------------- Test Case --------------------
nums = [100, 4, 200, 1, 3, 2]

result = longestConsecutive(nums)

print("Input:", nums)
print("Output:", result)

# Output:
# Input: [100, 4, 200, 1, 3, 2]
# Output: 4

# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n log n) - Sorting takes O(n log n).
# Space Complexity: O(1) auxiliary space for the algorithm,
#                   excluding sorting implementation details.
# ============================================================
