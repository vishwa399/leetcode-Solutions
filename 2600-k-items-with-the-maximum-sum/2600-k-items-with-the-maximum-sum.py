class Solution:
    def kItemsWithMaximumSum(self, numOnes, numZeros, numNegOnes, k):
        # Take as many 1s as possible
        ones = min(numOnes, k)
        k -= ones

        # Then take 0s
        zeros = min(numZeros, k)
        k -= zeros

        # Remaining items must be -1
        neg_ones = k

        return ones - neg_ones
        