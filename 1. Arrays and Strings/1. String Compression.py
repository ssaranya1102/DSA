# ============================================================
# Problem: String Compression
# Topic: Arrays and Strings
# Approach: Consecutive Character Counting
# ============================================================

# Description:
# Given an array of characters, compress consecutive repeating
# characters by replacing them with the character followed by
# its count.
#
# Example:
# Input:
# chars = ['a', 'a', 'b', 'b', 'c', 'c', 'c']
#
# Compression:
# aa -> a2
# bb -> b2
# ccc -> c3
#
# Compressed Representation:
# a2b2c3
#
# Output:
# 6
#
# Compressed Array:
# ['a', '2', 'b', '2', 'c', '3']
#
# Time Complexity: O(n)
# Space Complexity: O(n)
# ============================================================

def compress(chars):
    result = []
    i = 0

    while i < len(chars):
        count = 1

        while i + 1 < len(chars) and chars[i] == chars[i + 1]:
            count += 1
            i += 1

        result.append(chars[i])

        if count > 1:
            result.extend(list(str(count)))

        i += 1

    chars[:] = result
    return len(chars)


# Test Case
chars = ['a', 'a', 'b', 'b', 'c', 'c', 'c']

compressed_length = compress(chars)

print("Compressed Length:", compressed_length)
print("Compressed Array:", chars)

# Output:
# Compressed Length: 6
# Compressed Array: ['a', '2', 'b', '2', 'c', '3']

# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n)
# Space Complexity: O(n) - Extra result list is used.
# ============================================================
