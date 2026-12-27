
# ============================================================
# File: 02_palindrome.py
# Topic: Check if a string is palindrome
# ============================================================

def is_palindrome(s):

    # Convert the string to lowercase
    s = s.lower()

    # Two pointers
    left = 0
    right = len(s) - 1

    # Compare characters from both ends
    while left < right:

        if s[left] != s[right]:
            return False

        left += 1
        right -= 1

    return True


# Test cases
print(is_palindrome("madam"))
print(is_palindrome("hello"))
print(is_palindrome("Racecar"))


# ====================== AI PROMPT ======================

