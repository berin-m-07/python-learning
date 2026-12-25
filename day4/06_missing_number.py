
# ============================================================
# File: 06_missing_number.py
# Topic: Find the missing number in an array containing 1 to n
# ============================================================

def find_missing_number(arr):

    """
    Given an array containing numbers from 1 to n with one number missing,
    find the missing number.

    Approach:
    - Calculate the expected sum using n*(n+1)/2
    - Calculate the actual sum of the array
    - Missing number = expected sum - actual sum
    """

    n = len(arr) + 1  # Because one number is missing

    expected_sum = n * (n + 1) // 2

    actual_sum = sum(arr)

    return expected_sum - actual_sum


# Test cases

arr1 = [1, 2, 4, 5, 6]  # Missing 3

arr2 = [1, 2, 3, 4, 5, 6, 8]  # Missing 7

print("Missing number:", find_missing_number(arr1))

print("Missing number:", find_missing_number(arr2))


# -------------------- Practice Exercise --------------------

# Try solving the same problem using XOR
# (a very efficient approach)


# ====================== AI PROMPT ======================

