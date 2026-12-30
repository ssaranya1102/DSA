"""
Problem: Contiguous Array
Topic: Arrays / Hash Map / Prefix Sum
LeetCode: 525

Problem Description:
Given a binary array nums, return the maximum length of a contiguous
subarray with an equal number of 0 and 1.

Example 1:
Input:
nums = [0, 1]

Output:
2

Explanation:
The entire array contains one 0 and one 1.

Example 2:
Input:
nums = [0, 1, 0, 1]

Output:
4

Explanation:
The entire array contains two 0s and two 1s.

Approach 1: Brute Force

1. Start from every possible index i.
2. Initialize count_0 and count_1 to zero.
3. Extend the subarray using index j.
4. Count zeros and ones.
5. Whenever both counts are equal, calculate the subarray length.
6. Update max_length if the current length is greater.
7. Return the maximum length.

"""


def findMaxLength(nums):
    max_length = 0

    for i in range(len(nums)):
        count_0 = 0
        count_1 = 0

        for j in range(i, len(nums)):
            if nums[j] == 0:
                count_0 += 1
            else:
                count_1 += 1

            if count_0 == count_1:
                max_length = max(max_length, j - i + 1)

    return max_length


# Test Case 1
nums = [0, 1]
print(findMaxLength(nums))  # Output: 2

# Test Case 2
nums = [0, 1, 0, 1]
print(findMaxLength(nums))  # Output: 4

# Test Case 3
nums = [0, 0, 1, 1]
print(findMaxLength(nums))  # Output: 4

# Test Case 4
nums = [0, 0, 0]
print(findMaxLength(nums))  # Output: 0

# Test Case 5
nums = [1, 1, 0, 1, 0, 0, 1]
print(findMaxLength(nums))  # Output: 6


"""
Time Complexity: O(n^2)
    The outer loop runs n times.
    The inner loop can run up to n times.

Space Complexity: O(1)
    Only a few counter variables are used.
"""
