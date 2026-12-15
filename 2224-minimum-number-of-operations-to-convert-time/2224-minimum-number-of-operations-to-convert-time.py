class Solution:
    def convertTime(self, current: str, correct: str) -> int:
        # Convert current time to minutes
        h1 = int(current[:2])
        m1 = int(current[3:])
        current_minutes = h1 * 60 + m1

        # Convert correct time to minutes
        h2 = int(correct[:2])
        m2 = int(correct[3:])
        correct_minutes = h2 * 60 + m2

        # Difference in minutes
        diff = correct_minutes - current_minutes

        operations = 0

        # Use the largest operations first
        operations += diff // 60
        diff %= 60

        operations += diff // 15
        diff %= 15

        operations += diff // 5
        diff %= 5

        operations += diff

        return operations
        