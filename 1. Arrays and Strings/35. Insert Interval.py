"""
Problem: Insert Interval
Topic: Arrays / Intervals / Greedy
LeetCode: 57

Problem Description:
You are given an array of non-overlapping intervals sorted in ascending
order by their start times.

You are also given a new interval.

Insert the new interval into the existing intervals and merge overlapping
intervals if necessary.

Return the resulting array of non-overlapping intervals.

Example 1:
Input:
intervals = [[1, 3], [6, 9]]
newInterval = [2, 5]

Output:
[[1, 5], [6, 9]]

Explanation:
The new interval [2, 5] overlaps with [1, 3].
They merge into [1, 5].

Example 2:
Input:
intervals = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]]
newInterval = [4, 8]

Output:
[[1, 2], [3, 10], [12, 16]]

Explanation:
The new interval [4, 8] overlaps with [3, 5], [6, 7],
and [8, 10]. They merge into [3, 10].

Approach: Greedy

1. Initialize an empty result list.
2. Traverse all existing intervals.
3. If the current interval ends before the new interval starts:
   - Append the current interval to result.
4. If the current interval starts after the new interval ends:
   - Append newInterval to result.
   - Update newInterval to the current interval.
5. Otherwise, the intervals overlap:
   - Update the start to the minimum start value.
   - Update the end to the maximum end value.
6. After traversing all intervals, append newInterval.
7. Return result.

"""


def insert(intervals, newInterval):
    result = []

    for interval in intervals:

        # Current interval ends before new interval starts
        if interval[1] < newInterval[0]:
            result.append(interval)

        # Current interval starts after new interval ends
        elif interval[0] > newInterval[1]:
            result.append(newInterval)
            newInterval = interval

        # Overlapping intervals
        else:
            newInterval[0] = min(newInterval[0], interval[0])
            newInterval[1] = max(newInterval[1], interval[1])

    result.append(newInterval)

    return result


# Test Case 1
intervals = [[1, 3], [6, 9]]
newInterval = [2, 5]
print(insert(intervals, newInterval))
# Output: [[1, 5], [6, 9]]

# Test Case 2
intervals = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]]
newInterval = [4, 8]
print(insert(intervals, newInterval))
# Output: [[1, 2], [3, 10], [12, 16]]

# Test Case 3
intervals = []
newInterval = [5, 7]
print(insert(intervals, newInterval))
# Output: [[5, 7]]

# Test Case 4
intervals = [[1, 5]]
newInterval = [2, 3]
print(insert(intervals, newInterval))
# Output: [[1, 5]]

# Test Case 5
intervals = [[1, 2], [5, 6]]
newInterval = [3, 4]
print(insert(intervals, newInterval))
# Output: [[1, 2], [3, 4], [5, 6]]


"""
Time Complexity: O(n)
    We traverse the existing intervals exactly once.

Space Complexity: O(n)
    The result list stores the merged intervals.
"""
