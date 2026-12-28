
# ============================================================
# File: 03_frequency.py
# Topic: Count frequency of each character
# ============================================================

def char_frequency(s):

    # Create an empty dictionary
    freq = {}

    # Visit each character
    for ch in s:

        # Check whether character already exists
        if ch in freq:
            freq[ch] += 1

        else:
            freq[ch] = 1

    return freq


# Test the program
print(char_frequency("programming"))


# ====================== AI PROMPT ======================

