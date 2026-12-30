"""
Problem: Find First and Last Position of Element in Sorted Array
Topic: Arrays / Binary Search
LeetCode: 34

Problem Description:
Given an array of integers nums sorted in non-decreasing order,
find the starting and ending position of a given target value.

If the target is not found in the array, return [-1, -1].

You must write an algorithm with O(log n) runtime complexity.

Example 1:
Input:
nums = [5, 7, 7, 8, 8, 10]
target = 8

Output:
[3, 4]

Explanation:
The first occurrence of 8 is at index 3.
The last occurrence of 8 is at index 4.

Example 2:
Input:
nums = [1, 3, 5, 7, 9, 11]
target = 7

Output:
[3, 3]

Example 3:
Input:
nums = [1, 2, 3]
target = 4

Output:
[-1, -1]

Approach: Two Binary Searches

1. Initialize first and last to -1.
2. Perform the first binary search to find the first occurrence.
3. When target is found:
   - Store mid in first.
   - Continue searching the left half.
4. Perform the second binary search to find the last occurrence.
5. When target is found:
   - Store mid in last.
   - Continue searching the right half.
6. Return [first, last].

"""


def searchRange(nums, target):
    first = -1
    last = -1

    left = 0
    right = len(nums) - 1

    # Find first position
    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            first = mid
            right = mid - 1
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    left = 0
    right = len(nums) - 1

    # Find last position
    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            last = mid
            left = mid + 1
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return [first, last]


# Test Case 1
nums = [5, 7, 7, 8, 8, 10]
target = 8
print(searchRange(nums, target))  # Output: [3, 4]

# Test Case 2
nums = [1, 3, 5, 7, 9, 11]
target = 7
print(searchRange(nums, target))  # Output: [3, 3]

# Test Case 3
nums = [1, 2, 3]
target = 4
print(searchRange(nums, target))  # Output: [-1, -1]

# Test Case 4
nums = [2, 2, 2, 2, 2]
target = 2
print(searchRange(nums, target))  # Output: [0, 4]

# Test Case 5
nums = []
target = 0
print(searchRange(nums, target))  # Output: [-1, -1]


"""
Time Complexity: O(log n)
    Two binary searches are performed, each taking O(log n).

Space Complexity: O(1)
    Only a few variables are used.
"""
