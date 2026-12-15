class Solution:
    def maximum69Number(self, num):
        num = list(str(num))

        # Change the first 6 to 9
        for i in range(len(num)):
            if num[i] == '6':
                num[i] = '9'
                break

        return int(''.join(num))
        