class Solution:
    def splitNum(self, num):
        # Convert number to digits and sort them
        digits = sorted(str(num))

        num1 = ""
        num2 = ""

        # Distribute digits alternately
        for i in range(len(digits)):
            if i % 2 == 0:
                num1 += digits[i]
            else:
                num2 += digits[i]

        return int(num1) + int(num2)   