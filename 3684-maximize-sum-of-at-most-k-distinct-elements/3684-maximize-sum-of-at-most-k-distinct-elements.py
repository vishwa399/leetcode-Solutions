class Solution:
    def maxKDistinct(self, nums: list[int], k: int) -> list[int]:
        # Remove duplicates
        unique = set(nums)

        # Sort in descending order
        unique = sorted(unique, reverse=True)

        # Take at most k elements
        return unique[:k]