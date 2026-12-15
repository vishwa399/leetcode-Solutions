class Solution:
    def minTimeToType(self, word: str) -> int:
        current = 0
        seconds = 0

        for ch in word:
            target = ord(ch) - ord('a')

            distance = abs(target - current)

            # Minimum distance around the circle
            seconds += min(distance, 26 - distance)

            # Type the character
            seconds += 1

            current = target

        return seconds