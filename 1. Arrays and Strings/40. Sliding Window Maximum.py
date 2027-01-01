"""
Problem: Sliding Window Maximum
Topic: Arrays / Sliding Window
LeetCode: 239

Problem Description:
You are given an array of integers nums and a sliding window of size k
that moves from the left to the right.

Return the maximum value in each window.

Example 1:
Input:
nums = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3

Output:
[3, 3, 5, 5, 6, 7]

Explanation:
Window 1: [1, 3, -1]       Maximum = 3
Window 2: [3, -1, -3]      Maximum = 3
Window 3: [-1, -3, 5]      Maximum = 5
Window 4: [-3, 5, 3]       Maximum = 5
Window 5: [5, 3, 6]        Maximum = 6
Window 6: [3, 6, 7]        Maximum = 7

Approach 1: Brute Force + Sliding Window

1. Initialize an empty result list.
2. Traverse the array using a sliding window.
3. Extract k elements for each window using slicing.
4. Find the maximum element in the current window.
5. Append the maximum to the result list.
6. Return the result.

"""


def maxSlidingWindow(nums, k):
    result = []

    for i in range(len(nums) - k + 1):
        window = nums[i:i + k]
        result.append(max(window))

    return result


# Test Case 1
nums = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3
print(maxSlidingWindow(nums, k))
# Output: [3, 3, 5, 5, 6, 7]

# Test Case 2
nums = [1]
k = 1
print(maxSlidingWindow(nums, k))
# Output: [1]

# Test Case 3
nums = [1, -1]
k = 1
print(maxSlidingWindow(nums, k))
# Output: [1, -1]

# Test Case 4
nums = [9, 11]
k = 2
print(maxSlidingWindow(nums, k))
# Output: [11]

# Test Case 5
nums = [4, 3, 2, 1]
k = 2
print(maxSlidingWindow(nums, k))
# Output: [4, 3, 2]


"""
Time Complexity: O(n * k)
    There are n - k + 1 windows.
    Finding the maximum in each window takes O(k).

Space Complexity: O(k)
    Each window slice creates a temporary list of k elements.
    The output list requires O(n - k + 1) space.
"""
