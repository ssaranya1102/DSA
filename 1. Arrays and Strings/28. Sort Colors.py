"""
Problem: Sort Colors
Topic: Arrays / Counting
LeetCode: 75

Problem Description:
Given an array nums containing n objects colored red, white, or blue,
represented by 0, 1, and 2 respectively, sort them in-place so that
objects of the same color are adjacent.

The order should be:
0s first, then 1s, then 2s.

You must solve this problem without using the library sort function.

Example 1:
Input:
nums = [2, 0, 2, 1, 1, 0]

Output:
[0, 0, 1, 1, 2, 2]

Example 2:
Input:
nums = [2, 0, 1]

Output:
[0, 1, 2]

Approach: Counting

1. Initialize counters for 0, 1, and 2.
2. Traverse the array and count the occurrences of each number.
3. Start from index 0.
4. Fill the array with the counted number of zeros.
5. Continue filling with ones.
6. Fill the remaining positions with twos.
7. The array is now sorted in-place.

"""


def sortColors(nums):
    count_0 = 0
    count_1 = 0
    count_2 = 0

    for num in nums:
        if num == 0:
            count_0 += 1
        elif num == 1:
            count_1 += 1
        else:
            count_2 += 1

    index = 0

    for _ in range(count_0):
        nums[index] = 0
        index += 1

    for _ in range(count_1):
        nums[index] = 1
        index += 1

    for _ in range(count_2):
        nums[index] = 2
        index += 1


# Test Case 1
nums = [2, 0, 2, 1, 1, 0]
sortColors(nums)
print(nums)  # Output: [0, 0, 1, 1, 2, 2]

# Test Case 2
nums = [2, 0, 1]
sortColors(nums)
print(nums)  # Output: [0, 1, 2]

# Test Case 3
nums = [0, 0, 0]
sortColors(nums)
print(nums)  # Output: [0, 0, 0]

# Test Case 4
nums = [2, 2, 1, 1, 0, 0]
sortColors(nums)
print(nums)  # Output: [0, 0, 1, 1, 2, 2]

# Test Case 5
nums = [1]
sortColors(nums)
print(nums)  # Output: [1]


"""
Time Complexity: O(n)
    First traversal counts the numbers: O(n).
    Second traversal rewrites the array: O(n).

Space Complexity: O(1)
    Only three counters and one index are used.
"""
