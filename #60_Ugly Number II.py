
class Solution:
    def nthUglyNumber(self, n: int) -> int:
        # we start checking from num 1
        num = 1

        while n > 0:
            temp = num
            # check if the number is ugly or not 
            for x in [2, 3, 5]:
                while temp % x == 0:
                    temp //= x
            # if nothing returns its an ugly number
            if temp == 1:
                # decrease the count
                n -= 1

            if n == 0:
                return num

            num += 1
ans = Solution().nthUglyNumber(10)
print(ans)
