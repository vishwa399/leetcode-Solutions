class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}

        # Count frequency of each character
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        # Number of characters we need to remove completely
        remove = len(freq) - k

        if remove <= 0:
            return 0

        # Remove characters with smallest frequencies first
        frequencies = sorted(freq.values())

        return sum(frequencies[:remove])