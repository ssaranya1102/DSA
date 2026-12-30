"""
Problem: Find Pivot Index
Topic: Arrays / Prefix Sum
LeetCode: 724

Problem Description:
Given an array of integers nums, calculate the pivot index of this array.

The pivot index is the index where the sum of all numbers strictly
to the left of the index is equal to the sum of all numbers
strictly to the right of the index.

If no such index exists, return -1.

If there are multiple pivot indexes, return the leftmost one.

Example 1:
Input:
nums = [1, 7, 3, 6, 5, 6]

Output:
3

Explanation:
Left sum  = 1 + 7 + 3 = 11
Right sum = 5 + 6 = 11

Example 2:
Input:
nums = [1, 2, 3]

Output:
-1

Example 3:
Input:
nums = [2, 1, -1]

Output:
0

Approach: Total Sum + Running Left Sum

1. Calculate the total sum of the array.
2. Initialize left_sum to zero.
3. Traverse the array using index i.
4. Calculate right_sum by subtracting left_sum and nums[i]
   from the total sum.
5. If left_sum equals right_sum, return the current index.
6. Otherwise, add nums[i] to left_sum.
7. If no pivot index is found, return -1.

"""


def pivotIndex(nums):
    total_sum = sum(nums)
    left_sum = 0

    for i in range(len(nums)):
        right_sum = total_sum - left_sum - nums[i]

        if left_sum == right_sum:
            return i

        left_sum += nums[i]

    return -1


# Test Case 1
nums = [1, 7, 3, 6, 5, 6]
print(pivotIndex(nums))  # Output: 3

# Test Case 2
nums = [1, 2, 3]
print(pivotIndex(nums))  # Output: -1

# Test Case 3
nums = [2, 1, -1]
print(pivotIndex(nums))  # Output: 0

# Test Case 4
nums = [1, 0, 1]
print(pivotIndex(nums))  # Output: 1

# Test Case 5
nums = [0, 0, 0]
print(pivotIndex(nums))  # Output: 0


"""
Time Complexity: O(n)
    Calculating the total sum takes O(n).
    Traversing the array takes O(n).

Space Complexity: O(1)
    Only total_sum and left_sum are used.
"""
