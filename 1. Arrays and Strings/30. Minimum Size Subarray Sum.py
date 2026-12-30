"""
Problem: Minimum Size Subarray Sum
Topic: Arrays / Sliding Window
LeetCode: 209

Problem Description:
Given an array of positive integers nums and a positive integer target,
return the minimal length of a contiguous subarray whose sum is greater
than or equal to target.

If there is no such subarray, return 0.

Example 1:
Input:
target = 7
nums = [2, 3, 1, 2, 4, 3]

Output:
2

Explanation:
The subarray [4, 3] has a sum of 7 and is the smallest valid subarray.

Example 2:
Input:
target = 4
nums = [1, 4, 4]

Output:
1

Example 3:
Input:
target = 11
nums = [1, 1, 1, 1, 1, 1, 1, 1]

Output:
0

Approach: Sliding Window

1. Initialize left pointer to 0.
2. Initialize current_sum to 0.
3. Initialize min_length to infinity.
4. Expand the window by moving right through the array.
5. Add nums[right] to current_sum.
6. When current_sum >= target:
   - Update min_length using the current window length.
   - Remove nums[left] from current_sum.
   - Move left forward to shrink the window.
7. Continue until the window sum becomes smaller than target.
8. Return 0 if no valid window was found; otherwise return min_length.

"""


def minSubArrayLen(target, nums):
    left = 0
    current_sum = 0
    min_length = float("inf")

    for right in range(len(nums)):
        current_sum += nums[right]

        while current_sum >= target:
            min_length = min(min_length, right - left + 1)
            current_sum -= nums[left]
            left += 1

    return 0 if min_length == float("inf") else min_length


# Test Case 1
nums = [2, 3, 1, 2, 4, 3]
target = 7
print(minSubArrayLen(target, nums))  # Output: 2

# Test Case 2
nums = [1, 4, 4]
target = 4
print(minSubArrayLen(target, nums))  # Output: 1

# Test Case 3
nums = [1, 1, 1, 1, 1, 1, 1, 1]
target = 11
print(minSubArrayLen(target, nums))  # Output: 0

# Test Case 4
nums = [5, 1, 3, 5, 10, 7, 4, 9, 2, 8]
target = 15
print(minSubArrayLen(target, nums))  # Output: 2

# Test Case 5
nums = [1, 2, 3, 4, 5]
target = 15
print(minSubArrayLen(target, nums))  # Output: 5


"""
Time Complexity: O(n)
    Each element is added to and removed from the sliding window
    at most once.

Space Complexity: O(1)
    Only a few variables are used.
"""
