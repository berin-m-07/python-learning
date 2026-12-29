
# ============================================================
# File: 05_first_non_repeating.py
# Topic: First Non-Repeating Character
# ============================================================

def first_non_repeating_char(s):

    # Create an empty dictionary
    freq = {}

    # Count frequency of each character
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    # Find the first character appearing only once
    for ch in s:
        if freq[ch] == 1:
            return ch

    return None


# Test cases
print(first_non_repeating_char("swiss"))
print(first_non_repeating_char("programming"))
print(first_non_repeating_char("aabbcc"))


# AI LEARNING PROMPT
