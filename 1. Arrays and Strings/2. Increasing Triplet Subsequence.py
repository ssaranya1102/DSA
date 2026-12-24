# ============================================================
# Problem: Increasing Triplet Subsequence
# Topic: Arrays and Strings
# Approach: Greedy (Two Variables)
# ============================================================

# Description:
# Given an integer array nums, determine whether there exists
# an increasing triplet subsequence.
#
# A valid triplet must satisfy:
# i < j < k
# nums[i] < nums[j] < nums[k]
#
# Return True if such a triplet exists, otherwise return False.
#
# Example 1:
# Input:
# nums = [1, 2, 3, 4, 5]
#
# Output:
# True
#
# Explanation:
# The array is already increasing.
# 1 < 2 < 3 forms a valid increasing triplet.
#
# Example 2:
# Input:
# nums = [5, 4, 3, 2, 1]
#
# Output:
# False
#
# Explanation:
# The array is strictly decreasing.
# No increasing triplet subsequence exists.
#
# Example 3:
# Input:
# nums = [2, 1, 5, 0, 4, 6]
#
# Output:
# True
#
# Explanation:
# 1 < 4 < 6 forms a valid increasing triplet subsequence.
#
# ============================================================


def increasing_triplet(nums):
    first = float('inf')
    second = float('inf')

    for num in nums:
        if num <= first:
            first = num

        elif num <= second:
            second = num

        else:
            return True

    return False


# -------------------- Test Cases --------------------

nums1 = [1, 2, 3, 4, 5]
nums2 = [5, 4, 3, 2, 1]
nums3 = [2, 1, 5, 0, 4, 6]

print(increasing_triplet(nums1))
print(increasing_triplet(nums2))
print(increasing_triplet(nums3))

# Output:
# True
# False
# True


# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n) - Traverse the array once.
# Space Complexity: O(1) - Only two variables are used.
# ============================================================
