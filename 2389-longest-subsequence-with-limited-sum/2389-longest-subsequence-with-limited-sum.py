class Solution:
    def answerQueries(self, nums, queries):
        # Sort nums so we can always take the smallest elements
        nums.sort()

        # Prefix sums
        prefix = []
        total = 0

        for num in nums:
            total += num
            prefix.append(total)

        answer = []

        # For each query, find maximum number of elements
        for q in queries:
            count = 0

            for s in prefix:
                if s <= q:
                    count += 1
                else:
                    break

            answer.append(count)

        return answer
        