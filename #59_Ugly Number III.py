import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # we will find the lcm of all integers 
        # common between a,b means multiples which are common by both number
        ab = math.lcm(a, b)
        bc = math.lcm(b, c)
        ac = math.lcm(a, c)
        abc = math.lcm(a, b, c)

        # function to count multiples of a,b,c using inclusion-exclusion principle
        # there may be a case where a number is divisible by all 3 numbers
        # here we subtract common multiples if a number multiple of all three number then we subract all 3 number
        # we added for that case we will add a common multiple of all 3 numbers
        def count(x):
            return (x // a + x // b + x // c
                    - x // ab - x // bc - x // ac
                    + x // abc)

        l, r = 1, 2 * 10**9

        while l < r:
            # find the middle value
            mid = (l + r) // 2
            # if we have at least n ugly numbers    
            if count(mid) >= n:
                # search in left half
                r = mid
            else:
                # right half
                l = mid + 1

        return l

ans = Solution().nthUglyNumber(3,2,3,5)
print(ans)