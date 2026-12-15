class Solution:
    def getLongestSubsequence(self, words, groups):
        answer = [words[0]]

        for i in range(1, len(words)):
            if groups[i] != groups[i - 1]:
                answer.append(words[i])

        return answer