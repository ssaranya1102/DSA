"""
Problem: Find Minimum in Rotated Sorted Array
Topic: Arrays / Binary Search
LeetCode: 153

Problem Description:
Given an array of unique elements originally sorted in ascending order
and then rotated between 1 and n times, find the minimum element.

You must solve the problem in O(log n) time.

Example 1:
Input:
nums = [3, 4, 5, 1, 2]

Output:
1

Explanation:
The original sorted array was [1, 2, 3, 4, 5].
After rotation, the minimum element is 1.

Example 2:
Input:
nums = [4, 5, 6, 7, 0, 1, 2]

Output:
0

Example 3:
Input:
nums = [11, 13, 15, 17]

Output:
11

Approach: Binary Search

1. Initialize left = 0 and right = last index.
2. Calculate the middle index.
3. Compare nums[mid] with nums[right].
4. If nums[mid] > nums[right]:
   - The minimum is in the right half.
   - Move left to mid + 1.
5. Otherwise:
   - The minimum is in the left half, including mid.
   - Move right to mid.
6. Continue until left equals right.
7. Return nums[left].

"""


def findMin(nums):
    left = 0
    right = len(nums) - 1

    while left < right:
        mid = (left + right) // 2

        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid

    return nums[left]


# Test Case 1
nums = [3, 4, 5, 1, 2]
print(findMin(nums))  # Output: 1

# Test Case 2
nums = [4, 5, 6, 7, 0, 1, 2]
print(findMin(nums))  # Output: 0

# Test Case 3
nums = [11, 13, 15, 17]
print(findMin(nums))  # Output: 11

# Test Case 4
nums = [2, 1]
print(findMin(nums))  # Output: 1

# Test Case 5
nums = [1]
print(findMin(nums))  # Output: 1


"""
Time Complexity: O(log n)
    Binary search eliminates approximately half of the search space
    in each iteration.

Space Complexity: O(1)
    Only a few variables are used.
"""
