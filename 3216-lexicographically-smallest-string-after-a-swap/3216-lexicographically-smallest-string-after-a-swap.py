class Solution:
    def getSmallestString(self, s: str) -> str:
        s = list(s)

        for i in range(len(s) - 1):
            # Check if both digits have the same parity
            if int(s[i]) % 2 == int(s[i + 1]) % 2:
                
                # Swap only if it makes the string smaller
                if s[i] > s[i + 1]:
                    s[i], s[i + 1] = s[i + 1], s[i]
                    break

        return ''.join(s)