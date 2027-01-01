"""
Problem: Non-overlapping Intervals
Topic: Arrays / Intervals / Greedy / Sorting
LeetCode: 435

Problem Description:
Given an array of intervals where intervals[i] = [start, end],
return the minimum number of intervals you need to remove to make
the rest of the intervals non-overlapping.

Intervals that touch at endpoints are not considered overlapping.

Example 1:
Input:
intervals = [[1, 2], [2, 3], [3, 4], [1, 3]]

Output:
1

Explanation:
Remove [1, 3] to make the remaining intervals non-overlapping.

Example 2:
Input:
intervals = [[1, 2], [1, 2], [1, 2]]

Output:
2

Example 3:
Input:
intervals = [[1, 2], [2, 3]]

Output:
0

Approach: Greedy + Sorting

1. Sort intervals based on their ending time.
2. Initialize count = 0 to track removed intervals.
3. Initialize previous_end to negative infinity.
4. Traverse each interval.
5. If the current interval starts before previous_end:
   - It overlaps with the previously selected interval.
   - Increment count because the current interval is removed.
6. Otherwise:
   - Keep the current interval.
   - Update previous_end to its ending time.
7. Return the number of removed intervals.

Why sort by ending time?
Choosing the interval that finishes earliest leaves maximum
available space for the remaining intervals.

"""


def eraseOverlapIntervals(intervals):
    intervals.sort(key=lambda x: x[1])

    count = 0
    previous_end = float('-inf')

    for interval in intervals:
        if interval[0] < previous_end:
            count += 1
        else:
            previous_end = interval[1]

    return count


# Test Case 1
intervals = [[1, 2], [2, 3], [3, 4], [1, 3]]
print(eraseOverlapIntervals(intervals))  # Output: 1

# Test Case 2
intervals = [[1, 2], [1, 2], [1, 2]]
print(eraseOverlapIntervals(intervals))  # Output: 2

# Test Case 3
intervals = [[1, 2], [2, 3]]
print(eraseOverlapIntervals(intervals))  # Output: 0

# Test Case 4
intervals = [[1, 5], [2, 3], [3, 4], [4, 6]]
print(eraseOverlapIntervals(intervals))  # Output: 1

# Test Case 5
intervals = [[1, 10], [2, 3], [4, 5], [6, 7]]
print(eraseOverlapIntervals(intervals))  # Output: 1


"""
Time Complexity: O(n log n)
    Sorting intervals takes O(n log n).
    Traversing intervals takes O(n).

Space Complexity:
    O(1) auxiliary space for the greedy logic,
    excluding sorting implementation memory.
"""
