class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        # check the string from left to right and return the index whose first letter equals from both sides
        for i in range(n // 2 + 1):
            # if no index then return -1
            if s[i] == s[n - i - 1]:
                return i
        return -1

ans  = Solution().firstMatchingIndex("abcacbd")
print(ans)