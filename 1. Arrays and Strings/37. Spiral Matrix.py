"""
Problem: Spiral Matrix
Topic: Arrays / Matrix / Simulation
LeetCode: 54

Problem Description:
Given an m x n matrix, return all elements of the matrix in spiral order.

Spiral order means:
1. Move Right
2. Move Down
3. Move Left
4. Move Up
5. Repeat until all elements are visited.

Example 1:
Input:
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

Output:
[1, 2, 3, 6, 9, 8, 7, 4, 5]

Example 2:
Input:
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]

Output:
[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]

Approach: Simulation + Visited Matrix

1. Calculate the number of rows and columns.
2. Create a visited matrix to track visited positions.
3. Define four movement directions:
   - Right
   - Down
   - Left
   - Up
4. Start from the top-left position (0, 0).
5. Add the current element to the result.
6. Mark the current position as visited.
7. Calculate the next position based on the current direction.
8. If the next position is outside the matrix or already visited:
   - Change direction clockwise.
9. Continue until all matrix elements are visited.
10. Return the result.

"""


def spiralOrder(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    visited = [[False] * cols for _ in range(rows)]

    directions = [
        (0, 1),   # Right
        (1, 0),   # Down
        (0, -1),  # Left
        (-1, 0)   # Up
    ]

    result = []
    row = 0
    col = 0
    direction = 0

    for _ in range(rows * cols):
        result.append(matrix[row][col])
        visited[row][col] = True

        dr, dc = directions[direction]

        next_row = row + dr
        next_col = col + dc

        # Change direction if next position is invalid or visited
        if (next_row < 0 or next_row >= rows or
            next_col < 0 or next_col >= cols or
            visited[next_row][next_col]):

            direction = (direction + 1) % 4

            dr, dc = directions[direction]

        row += dr
        col += dc

    return result


# Test Case 1
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(spiralOrder(matrix))
# Output: [1, 2, 3, 6, 9, 8, 7, 4, 5]

# Test Case 2
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]
print(spiralOrder(matrix))
# Output: [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]

# Test Case 3
matrix = [[1]]
print(spiralOrder(matrix))
# Output: [1]

# Test Case 4
matrix = [
    [1, 2],
    [3, 4]
]
print(spiralOrder(matrix))
# Output: [1, 2, 4, 3]

# Test Case 5
matrix = [
    [1, 2, 3]
]
print(spiralOrder(matrix))
# Output: [1, 2, 3]


"""
Time Complexity: O(m * n)
    Every matrix element is visited exactly once.

Space Complexity: O(m * n)
    The visited matrix requires O(m * n) space.
    The result list also stores O(m * n) elements.
"""
