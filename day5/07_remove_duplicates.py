
# ============================================================
# File: 07_remove_duplicates.py
# Topic: Remove Duplicates from a Sorted Array
# Approach: Two Pointers
# ============================================================

def remove_duplicates(arr):

    # If the array is empty, return 0
    if len(arr) == 0:
        return 0

    # Pointer i tracks the last unique element
    i = 0

    # Pointer j checks the remaining elements
    for j in range(1, len(arr)):

        # Check whether the current element is different
        if arr[j] != arr[i]:

            # Move the unique element pointer
            i += 1

            # Place the new unique element
            arr[i] = arr[j]

    # Return the number of unique elements
    return i + 1


# Example input
arr = [1, 1, 2, 2, 3, 4, 4, 5]

print("Original array:", arr)

# Remove duplicates
new_length = remove_duplicates(arr)

# Display the unique elements
print("New length:", new_length)
print("Array after removing duplicates:", arr[:new_length])


# ============================================================
# Practice Exercise
# Try modifying the program to remove duplicates
# from an unsorted array using an extra set.
# ============================================================


# ====================== AI LEARNING PROMPT ==================
