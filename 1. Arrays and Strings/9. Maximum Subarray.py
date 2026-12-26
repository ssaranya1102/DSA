
# ============================================================
# Problem: Maximum Subarray
# Topic: Arrays
# Approach: Kadane's Algorithm
# ============================================================

# Description:
# Given an integer array nums, find the subarray with the
# largest sum and return its sum.
#
# A subarray is a contiguous part of an array.
#
# Example:
# Input:
# nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
#
# Output:
# 6
#
# Explanation:
# The subarray [4, -1, 2, 1] has the largest sum.
#
# Maximum Sum = 4 + (-1) + 2 + 1 = 6.
#
# ============================================================
# Approach: Kadane's Algorithm
#
# Step 1: Initialize current_sum with the first element.
#
# Step 2: Initialize max_sum with the first element.
#
# Step 3: Traverse the array starting from the second element.
#
# Step 4: Decide whether to start a new subarray with the
#         current number or extend the existing subarray.
#
# Step 5: Update current_sum with the larger value.
#
# Step 6: Update max_sum if current_sum is greater.
#
# Step 7: Return max_sum after completing the loop.
#
# ============================================================

def maxSubArray(nums):
    current_sum = nums[0]
    max_sum = nums[0]

    for num in nums[1:]:

        # Start a new subarray or extend the existing one
        current_sum = max(num, current_sum + num)

        # Update maximum subarray sum
        max_sum = max(max_sum, current_sum)

    return max_sum


# -------------------- Test Case --------------------
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

result = maxSubArray(nums)

print("Input:", nums)
print("Output:", result)

# Output:
# Input: [-2, 1, -3, 4, -1, 2, 1, -5, 4]
# Output: 6

# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n) - Each element is checked once.
# Space Complexity: O(1) - Only a few variables are used.
# ============================================================
