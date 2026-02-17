"""
Please implement count_words() according to the documentation. There is an example input/output below.
"""

# Example:
# Input: "Rasika has a cat. Ellen has a cat."
# Output: {Rasika: 1, has: 2, a: 2, cat.: 2, Ellen: 1}
# (The keys are the words that appear in the text, and the values are the number of times that each word appears.)
# To obtain the words in a string, you may split it using a space as the delimiter (ignoring the issues with punctuation).


def count_words(text: str) -> dict[str, int]:
    words = text.split()  
    counts = {}
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts
