"""
Problem: 4Sum
Topic: Arrays / Sorting / Two Pointers
LeetCode: 18

Problem Description:
Given an array nums of n integers and an integer target, return all
unique quadruplets [nums[i], nums[j], nums[left], nums[right]] such that:

nums[i] + nums[j] + nums[left] + nums[right] == target

The solution must not contain duplicate quadruplets.

Example 1:
Input:
nums = [1, 0, -1, 0, -2, 2]
target = 0

Output:
[[-2, -1, 1, 2],
 [-2, 0, 0, 2],
 [-1, 0, 0, 1]]

Example 2:
Input:
nums = [2, 2, 2, 2, 2]
target = 8

Output:
[[2, 2, 2, 2]]

Approach: Sorting + Nested Loops + Two Pointers

1. Sort the array.
2. Fix the first element using index i.
3. Skip duplicate values for i.
4. Fix the second element using index j.
5. Skip duplicate values for j.
6. Use left and right pointers to find the remaining two elements.
7. Calculate the sum of all four elements.
8. If the sum equals target, add the quadruplet to result.
9. Move both pointers and skip duplicate values.
10. If the sum is smaller, move left forward.
11. If the sum is larger, move right backward.
12. Return all unique quadruplets.

"""


def fourSum(nums, target):
    nums.sort()
    result = []
    n = len(nums)

    for i in range(n - 3):
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        for j in range(i + 1, n - 2):
            if j > i + 1 and nums[j] == nums[j - 1]:
                continue

            left = j + 1
            right = n - 1

            while left < right:
                current_sum = nums[i] + nums[j] + nums[left] + nums[right]

                if current_sum == target:
                    result.append([
                        nums[i], nums[j], nums[left], nums[right]
                    ])

                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

                elif current_sum < target:
                    left += 1
                else:
                    right -= 1

    return result


# Test Case 1
nums = [1, 0, -1, 0, -2, 2]
target = 0
print(fourSum(nums, target))
# Output: [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]

# Test Case 2
nums = [2, 2, 2, 2, 2]
target = 8
print(fourSum(nums, target))
# Output: [[2, 2, 2, 2]]

# Test Case 3
nums = [0, 0, 0, 0]
target = 0
print(fourSum(nums, target))
# Output: [[0, 0, 0, 0]]

# Test Case 4
nums = [1, 2, 3, 4]
target = 100
print(fourSum(nums, target))
# Output: []


"""
Time Complexity: O(n^3)
    Sorting takes O(n log n).
    Two nested loops take O(n^2).
    The two-pointer traversal takes O(n) for each pair.

Space Complexity:
    O(1) auxiliary space excluding the result and sorting memory.
    O(m) space for storing m unique quadruplets in the result.
"""
