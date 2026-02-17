"""
When we process text in machine learning, we often use character ngrams instead of entire words, to avoid dealing with punctuation and typos.
For example, the text "Rasika", with a value of n=4, has these character ngrams: "Rasi", "asik", and "sika".
Each of these character ngrams appears once in "Rasika", and each of them appears twice in "RasikaRasika"
(and "RasikaRasika" also has the additional character ngrams "ikaR", "kaRa", and "aRas", each of which appears once).

Please implement count_char_n_grams() below according to the comments describing its functionality.
You will need to write the documentation.
"""

def count_char_n_grams(text: str, n: int = 3) -> dict[str, int]:
    counts = {}
    for i in range(len(text) - n + 1):
        ngram = text[i:i + n]
        if ngram in counts:
            counts[ngram] += 1
        else:
            counts[ngram] = 1
    return counts

