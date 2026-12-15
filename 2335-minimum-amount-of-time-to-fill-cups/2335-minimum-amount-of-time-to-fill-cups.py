class Solution:
    def fillCups(self, amount: List[int]) -> int:
        total = sum(amount)
        max_amount = max(amount)

        # If one type has more cups than the other two combined
        if max_amount > total - max_amount:
            return max_amount

        # Otherwise, we can pair cups efficiently
        return (total + 1) // 2