from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:

        @lru_cache(None)
        def solve(i: int, j: int, diff: int) -> bool:

            if i == len(s1) and j == len(s2):
                return diff == 0

            # Digits in s1
            if i < len(s1) and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, len(s1))):
                    if not s1[k].isdigit():
                        break

                    num = num * 10 + int(s1[k])

                    if solve(k + 1, j, diff + num):
                        return True

            # Digits in s2
            if j < len(s2) and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, len(s2))):
                    if not s2[k].isdigit():
                        break

                    num = num * 10 + int(s2[k])

                    if solve(i, k + 1, diff - num):
                        return True

            # s1 has extra unmatched characters
            if diff > 0 and j < len(s2) and s2[j].isalpha():
                if solve(i, j + 1, diff - 1):
                    return True

            # s2 has extra unmatched characters
            if diff < 0 and i < len(s1) and s1[i].isalpha():
                if solve(i + 1, j, diff + 1):
                    return True

            # Both sides balanced, characters must match
            if diff == 0 and i < len(s1) and j < len(s2) and s1[i] == s2[j]:
                if solve(i + 1, j + 1, diff):
                    return True

            return False

        return solve(0, 0, 0)

ans = Solution().possiblyEquals("internationalization","i18n")
print(ans)