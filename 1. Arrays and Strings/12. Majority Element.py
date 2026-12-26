
# ============================================================
# Problem: Majority Element
# Topic: Arrays
# Approach: Boyer-Moore Voting Algorithm
# ============================================================

# Description:
# Given an integer array nums, find the majority element.
#
# The majority element is the element that appears more
# than n // 2 times in the array.
#
# You may assume that the majority element always exists.
#
# Example:
# Input:
# nums = [2, 2, 1, 1, 1, 2, 2]
#
# Output:
# 2
#
# Explanation:
# The number 2 appears 4 times in the array.
#
# Array Length = 7
# Majority Threshold = 7 // 2 = 3
#
# Since 2 appears more than 3 times, it is the majority element.
#
# ============================================================
# Approach: Boyer-Moore Voting Algorithm
#
# Step 1: Initialize candidate as None.
#
# Step 2: Initialize count as 0.
#
# Step 3: Traverse the array one element at a time.
#
# Step 4: If count becomes 0, select the current number
#         as the new candidate.
#
# Step 5: If the current number matches the candidate,
#         increment count.
#
# Step 6: Otherwise, decrement count.
#
# Step 7: Return candidate after completing the loop.
#
# ============================================================

def majorityElement(nums):
    candidate = None
    count = 0

    for num in nums:

        # Select a new candidate when count becomes zero
        if count == 0:
            candidate = num

        # Increment or decrement the candidate count
        if num == candidate:
            count += 1
        else:
            count -= 1

    return candidate


# -------------------- Test Case --------------------
nums = [2, 2, 1, 1, 1, 2, 2]

result = majorityElement(nums)

print("Input:", nums)
print("Output:", result)

# Output:
# Input: [2, 2, 1, 1, 1, 2, 2]
# Output: 2

# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n) - Each element is checked once.
# Space Complexity: O(1) - Only two variables are used.
# ============================================================
