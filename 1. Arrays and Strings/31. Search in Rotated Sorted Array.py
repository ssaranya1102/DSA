"""
Problem: Search in Rotated Sorted Array
Topic: Arrays / Binary Search
LeetCode: 33

Problem Description:
Given an integer array nums sorted in ascending order and then rotated
at an unknown pivot, search for a given target.

Return the index of target if it exists in nums.
Otherwise, return -1.

The array contains distinct values.

Example 1:
Input:
nums = [4, 5, 6, 7, 0, 1, 2]
target = 0

Output:
4

Explanation:
The target 0 is found at index 4.

Example 2:
Input:
nums = [4, 5, 6, 7, 0, 1, 2]
target = 3

Output:
-1

Example 3:
Input:
nums = [1]
target = 0

Output:
-1

Approach: Modified Binary Search

1. Initialize left and right pointers.
2. Calculate the middle index.
3. If nums[mid] equals target, return mid.
4. Check whether the left half is sorted.
5. If the left half is sorted:
   - Check whether target lies within that half.
   - If yes, search the left half.
   - Otherwise, search the right half.
6. If the right half is sorted:
   - Check whether target lies within that half.
   - If yes, search the right half.
   - Otherwise, search the left half.
7. If target is not found, return -1.

"""


def search(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid

        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1


# Test Case 1
nums = [4, 5, 6, 7, 0, 1, 2]
target = 0
print(search(nums, target))  # Output: 4

# Test Case 2
nums = [4, 5, 6, 7, 0, 1, 2]
target = 3
print(search(nums, target))  # Output: -1

# Test Case 3
nums = [1]
target = 0
print(search(nums, target))  # Output: -1

# Test Case 4
nums = [3, 1]
target = 1
print(search(nums, target))  # Output: 1

# Test Case 5
nums = [5, 6, 7, 8, 1, 2, 3, 4]
target = 6
print(search(nums, target))  # Output: 1


"""
Time Complexity: O(log n)
    Each iteration eliminates approximately half of the search space.

Space Complexity: O(1)
    Only a few variables are used.
"""
