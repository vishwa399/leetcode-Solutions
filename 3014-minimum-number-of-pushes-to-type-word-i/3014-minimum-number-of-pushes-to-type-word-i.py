class Solution:
    def minimumPushes(self, word: str) -> int:
        n = len(word)

        # 8 keys, so every group of 8 letters
        # gets the same push count.
        pushes = 0

        for i in range(n):
            pushes += (i // 8) + 1

        return pushes