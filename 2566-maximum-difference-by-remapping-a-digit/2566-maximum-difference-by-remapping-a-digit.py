class Solution:
    def minMaxDifference(self, num):
        s = str(num)

        # Find first digit that is not 9 for maximum
        max_digit = None
        for ch in s:
            if ch != '9':
                max_digit = ch
                break

        if max_digit is None:
            maximum = num
        else:
            maximum = int(s.replace(max_digit, '9'))

        # Find first digit for minimum
        min_digit = s[0]
        minimum = int(s.replace(min_digit, '0'))

        return maximum - minimum
        