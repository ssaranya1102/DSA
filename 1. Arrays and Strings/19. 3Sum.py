
# ============================================================
# Problem: 3Sum
# Topic: Arrays and Strings
# Approach: Sorting + Two Pointers
# Problem Number: LeetCode 15
# ============================================================

# Description:
# Given an integer array nums, return all unique triplets
# [nums[i], nums[j], nums[k]] such that:
#
# i != j
# i != k
# j != k
#
# nums[i] + nums[j] + nums[k] == 0
#
# The solution must not contain duplicate triplets.
#
# Example:
# Input:
# nums = [-1, 0, 1, 2, -1, -4]
#
# Output:
# [[-1, -1, 2], [-1, 0, 1]]
#
# Explanation:
# Triplet 1: -1 + -1 + 2 = 0
# Triplet 2: -1 +  0 + 1 = 0
#
# Both triplets are unique.
#
# ============================================================
# Approach: Sorting + Two Pointers
#
# Step 1: Sort the array in ascending order.
#
# Step 2: Traverse the array using pointer i.
#         Treat nums[i] as the first element of the triplet.
#
# Step 3: Skip duplicate values of nums[i] to avoid
#         generating duplicate triplets.
#
# Step 4: Initialize two pointers:
#         left  = i + 1
#         right = len(nums) - 1
#
# Step 5: Calculate the sum of the three elements.
#
# Step 6: If the sum is zero:
#         Add the triplet to the result.
#         Move both pointers inward.
#         Skip duplicate values.
#
# Step 7: If the sum is less than zero:
#         Move left forward to increase the sum.
#
# Step 8: If the sum is greater than zero:
#         Move right backward to decrease the sum.
#
# Step 9: Return all unique triplets.
#
# ============================================================

def threeSum(nums):
    nums.sort()
    result = []

    for i in range(len(nums)):

        # Skip duplicate first elements
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left = i + 1
        right = len(nums) - 1

        while left < right:
            total = nums[i] + nums[left] + nums[right]

            # Found a triplet with sum zero
            if total == 0:
                result.append([nums[i], nums[left], nums[right]])

                left += 1
                right -= 1

                # Skip duplicate left values
                while left < right and nums[left] == nums[left - 1]:
                    left += 1

                # Skip duplicate right values
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

            # Sum is too small
            elif total < 0:
                left += 1

            # Sum is too large
            else:
                right -= 1

    return result


# -------------------- Test Case 1 --------------------
nums = [-1, 0, 1, 2, -1, -4]

result = threeSum(nums)

print("Input:", [-1, 0, 1, 2, -1, -4])
print("Output:", result)

# Output:
# Input: [-1, 0, 1, 2, -1, -4]
# Output: [[-1, -1, 2], [-1, 0, 1]]


# -------------------- Test Case 2 --------------------
nums = [0, 0, 0, 0]

result = threeSum(nums)

print("Input:", [0, 0, 0, 0])
print("Output:", result)

# Output:
# Input: [0, 0, 0, 0]
# Output: [[0, 0, 0]]


# -------------------- Test Case 3 --------------------
nums = [1, 2, -2, -1]

result = threeSum(nums)

print("Input:", [1, 2, -2, -1])
print("Output:", result)

# Output:
# Input: [1, 2, -2, -1]
# Output: []


# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n^2)
# Sorting takes O(n log n).
# The outer loop runs O(n) times.
# The two-pointer traversal takes O(n) per iteration.
#
# Space Complexity:
# O(1) auxiliary space, excluding the output.
# Sorting may use implementation-dependent stack space.
# The result list requires additional space for triplets.
# ============================================================
