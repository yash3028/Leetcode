from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n1,n2 = 0,0
        mini = min(nums)
        for num in nums:
            if abs(num) > abs(n1):
                n2 = n1
                n1 = num
            elif abs(num) > abs(n2):
                n2 = num
        p1 = n1 * n2
        if p1<0:
            return p1 * (-10 ** 5)
        else:
            return p1 * (10 ** 5)
        print(n1,n2,p1,mini)


ans = Solution().maxProduct([-5,7,0])
print(ans)