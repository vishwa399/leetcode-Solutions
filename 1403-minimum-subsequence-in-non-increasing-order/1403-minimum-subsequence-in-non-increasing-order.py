class Solution:
    def minSubsequence(self, nums):
        total = sum(nums)
        nums.sort(reverse=True)

        result = []
        current = 0

        for num in nums:
            result.append(num)
            current += num

            # Selected sum must be strictly greater
            # than the sum of remaining elements
            if current > total - current:
                break

        return result
        