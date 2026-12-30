"""
Problem: 3Sum Closest
Topic: Arrays / Sorting / Two Pointers
LeetCode: 16

Problem Description:
Given an integer array nums and an integer target, find three integers
in nums such that their sum is closest to target.

Return the sum of the three integers.

You may assume that each input has exactly one solution.

Example 1:
Input:
nums = [-1, 2, 1, -4]
target = 1

Output:
2

Explanation:
The sum -1 + 2 + 1 = 2 is closest to target 1.

Example 2:
Input:
nums = [0, 0, 0]
target = 1

Output:
0

Approach: Sorting + Two Pointers

1. Sort the array.
2. Initialize closest with the sum of the first three elements.
3. Fix one element using index i.
4. Set left = i + 1 and right = last index.
5. Calculate the sum of nums[i], nums[left], and nums[right].
6. If the current sum is closer to target, update closest.
7. If current_sum equals target, return immediately.
8. If current_sum is smaller than target, move left forward.
9. Otherwise, move right backward.
10. Return closest after checking all combinations.

"""


def threeSumClosest(nums, target):
    nums.sort()
    closest = nums[0] + nums[1] + nums[2]

    for i in range(len(nums) - 2):
        left = i + 1
        right = len(nums) - 1

        while left < right:
            current_sum = nums[i] + nums[left] + nums[right]

            if abs(current_sum - target) < abs(closest - target):
                closest = current_sum

            if current_sum == target:
                return current_sum
            elif current_sum < target:
                left += 1
            else:
                right -= 1

    return closest


# Test Case 1
nums = [-1, 2, 1, -4]
target = 1
print(threeSumClosest(nums, target))  # Output: 2

# Test Case 2
nums = [0, 0, 0]
target = 1
print(threeSumClosest(nums, target))  # Output: 0

# Test Case 3
nums = [1, 1, 1, 0]
target = 100
print(threeSumClosest(nums, target))  # Output: 3

# Test Case 4
nums = [1, 2, 4, 8, 16, 32]
target = 15
print(threeSumClosest(nums, target))  # Output: 14


"""
Time Complexity: O(n^2)
    Sorting takes O(n log n).
    The outer loop runs O(n) times.
    The two-pointer traversal takes O(n) per outer iteration.

Space Complexity:
    O(1) auxiliary space for the two-pointer logic,
    excluding the sorting implementation's internal memory.
"""
