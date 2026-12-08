def reverse_string(s):
    """Return the reverse of the input string."""
    return s[::-1]

def is_palindrome(s):
    """Check if the input string is a palindrome."""
    s = s.lower().replace(" ", "")
    return s == s[::-1]

def count_vowels(s):
    """Count the number of vowels in the input string."""
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)

def count_consonants(s):
    """Count the number of consonants in the input string."""
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char.isalpha() and char not in vowels)

def to_uppercase(s):
    """Convert the input string to uppercase."""
    return s.upper()

def to_lowercase(s):
    """Convert the input string to lowercase."""
    return s.lower()

def capitalize_string(s):
    """Capitalize the first letter of each word in the input string."""
    return s.title()

def remove_whitespace(s):
    """Remove all whitespace from the input string."""
    return ''.join(s.split())

def is_anagram(s1, s2):
    """Check if two strings are anagrams of each other."""
    return sorted(s1.replace(" ", "").lower()) == sorted(s2.replace(" ", "").lower())