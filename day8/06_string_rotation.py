
# ============================================================
# File: 06_string_rotation.py
# Topic: Check String Rotation
# ============================================================

def is_rotation(s1, s2):

    # Check whether both strings have equal length
    if len(s1) != len(s2):
        return False

    # Concatenate the first string with itself
    return s2 in (s1 + s1)


# Test cases
print(is_rotation("ABCD", "CDAB"))
print(is_rotation("ABCD", "ACBD"))
print(is_rotation("waterbottle", "erbottlewat"))


