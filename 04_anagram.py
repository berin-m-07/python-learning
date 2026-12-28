
# ============================================================
# File: 04_anagram.py
# Topic: Check if two strings are anagrams
# ============================================================

def is_anagram(s1, s2):

    # Check whether both strings have equal length
    if len(s1) != len(s2):
        return False

    # Sort both strings and compare
    return sorted(s1) == sorted(s2)


# Test cases
print(is_anagram("listen", "silent"))  # True
print(is_anagram("hello", "world"))    # False


# ====================== AI PROMPT ======================

