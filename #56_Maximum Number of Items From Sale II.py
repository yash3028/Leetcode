from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        # count the frequency of factors
        freq = [0] * (n + 1)
        cheapest = float('inf')
        for f, p in items:
            freq[f] += 1
            cheapest = min(cheapest, p)

        # find the number of items whose factor is multiple of currnent iterm
        free = [0] * (n + 1)
        for f in range(1, n + 1):
            for k in range(f, n + 1, f):
                free[f] += freq[k]

        # store items which can give two copies and its price should less twice of cheapest items
        # beacuse if we a item which is factor of another item but the budget is used for just one item we get two copies
        # but if we buy two cheapest items still left with budget then its the best case possible
        res = []
        for f, p in items:
            count = free[f] - 1
            if count > 0 and p < 2 * cheapest:
                res.append((p, count))

        res.sort()
        ans = 0
        for p, count in res:
            buy = min(count, budget // p)
            ans += buy * 2
            budget -= buy * p
        # buy cheapest with remaining budget
        ans += budget // cheapest
        return ans

ans = Solution().maximumSaleItems([[1, 6], [2, 4], [3, 5]],19)
print(ans)