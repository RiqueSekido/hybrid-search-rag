"""Spelling correction with character bigrams, Jaccard and edit distance."""

from collections import defaultdict
from functools import lru_cache


def bigrams(term):
    padded = "$" + term + "$"
    return {padded[i:i + 2] for i in range(len(padded) - 1)}


def edit_distance(left, right):
    """Levenshtein distance with insertion, deletion and substitution costs of one."""
    previous = list(range(len(right) + 1))
    for i, a in enumerate(left, 1):
        current = [i]
        for j, b in enumerate(right, 1):
            current.append(min(current[-1] + 1, previous[j] + 1,
                               previous[j - 1] + (a != b)))
        previous = current
    return previous[-1]


class SpellingCorrector:
    def __init__(self, vocabulary, frequencies):
        self.vocabulary = set(vocabulary)
        self.frequencies = frequencies
        self.grams = {word: bigrams(word) for word in self.vocabulary}
        self.index = defaultdict(set)
        for word, grams in self.grams.items():
            for gram in grams:
                self.index[gram].add(word)

    @lru_cache(maxsize=4096)
    def correct(self, word, threshold):
        if word in self.vocabulary:
            return word
        grams = bigrams(word)
        candidates = set()
        for gram in grams:
            candidates.update(self.index.get(gram, ()))
        choices = []
        for candidate in candidates:
            if abs(len(candidate) - len(word)) > 2:
                continue
            other = self.grams[candidate]
            jaccard = len(grams & other) / len(grams | other)
            if jaccard >= threshold:
                distance = edit_distance(word, candidate)
                if distance <= 2:
                    choices.append((distance, -jaccard,
                                    -self.frequencies[candidate], candidate))
        return min(choices)[-1] if choices else word
