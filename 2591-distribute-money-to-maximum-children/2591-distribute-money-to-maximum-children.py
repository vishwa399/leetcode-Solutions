class Solution:
    def distMoney(self, money, children):
        # Give every child $1 first
        money -= children

        if money < 0:
            return -1

        # Each child needs 7 more dollars to reach $8
        count = min(money // 7, children)
        money -= count * 7
        children -= count

        # If everyone gets exactly $8, but extra money remains,
        # we must adjust one child.
        if children == 0:
            if money > 0:
                count -= 1
            return count

        # If one remaining child would get $4, avoid it
        if children == 1 and money == 3:
            count -= 1

        return count
        