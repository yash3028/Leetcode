import math


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(math.sqrt(n))

ans = Solution().bulbSwitch(3)
print(ans)