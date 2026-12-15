class Solution:
    def maxSum(self, nums: list[int]) -> int:
        unique = set()
        total = 0

        for num in nums:
            if num > 0 and num not in unique:
                unique.add(num)
                total += num

        # We cannot make the array empty
        if total == 0:
            return max(nums)

        return total