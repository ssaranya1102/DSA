"""
Problem: Kth Largest Element in an Array
Topic: Arrays / Sorting
LeetCode: 215

Problem Description:
Given an integer array nums and an integer k, return the kth largest
element in the array.

Note:
The kth largest element is based on sorted order, not distinct elements.

Example 1:
Input:
nums = [3, 2, 3, 1, 2, 4, 5, 5, 6]
k = 4

Output:
4

Explanation:
Sorted in descending order:
[6, 5, 5, 4, 3, 3, 2, 2, 1]

The 4th largest element is 4.

Example 2:
Input:
nums = [3, 2, 1, 5, 6, 4]
k = 2

Output:
5

Approach: Sorting

1. Sort the array in descending order.
2. The largest element will be at index 0.
3. The kth largest element will be at index k - 1.
4. Return nums[k - 1].

"""


def findKthLargest(nums, k):
    nums.sort(reverse=True)
    return nums[k - 1]


# Test Case 1
nums = [3, 2, 3, 1, 2, 4, 5, 5, 6]
k = 4
print(findKthLargest(nums, k))  # Output: 4

# Test Case 2
nums = [3, 2, 1, 5, 6, 4]
k = 2
print(findKthLargest(nums, k))  # Output: 5

# Test Case 3
nums = [7, 7, 7, 7, 7]
k = 3
print(findKthLargest(nums, k))  # Output: 7

# Test Case 4
nums = [1]
k = 1
print(findKthLargest(nums, k))  # Output: 1


"""
Time Complexity: O(n log n)
    Sorting the array takes O(n log n).

Space Complexity:
    Python's list.sort() uses O(n) worst-case auxiliary memory
    depending on the sorting implementation.

Note:
    nums.sort(reverse=True) modifies the original array.
"""
