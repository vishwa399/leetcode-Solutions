class Solution:
    def diStringMatch(self, s):
        n = len(s)
        result = []
        low = 0
        high = n

        for ch in s:
            if ch == 'I':
                result.append(low)
                low += 1
            else:
                result.append(high)
                high -= 1

        result.append(low)

        return result