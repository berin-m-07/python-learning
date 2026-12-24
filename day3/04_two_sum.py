
# ============================================================
# File: 04_two_sum.py
# Topic: Two Sum Problem
# ============================================================


# Method 1: Brute Force Approach
# Time Complexity: O(n^2)

def two_sum(arr, target):

    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):

            if arr[i] + arr[j] == target:
                return True

    return False


# Example input
arr = [2, 7, 11, 15]
target = 9

# Display result
print("Brute Force Approach:")
print(two_sum(arr, target))


# ============================================================
# Method 2: Better Approach Using Set
# Time Complexity: O(n)
# ============================================================

def two_sum_better(arr, target):

    seen = set()

    for num in arr:

        if target - num in seen:
            return True

        seen.add(num)

    return False


# Display result
print("Better Approach Using Set:")
print(two_sum_better(arr, target))


# ============================================================
# End of Program
# ============================================================
