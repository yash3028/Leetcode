#2262. Total Appeal of A String
class Solution:
    def appealSum(self, s: str) -> int:

        # stores the last seen index of each character
        arr = [-1] * 26
        res = 0
        n = len(s)

        # iterate through string
        for i in range(n):
            # convert the current character into an index
            idx = ord(s[i]) - ord('a')
            # get the previous occurrence index of the current character
            # as we need to ignore if a char appear twice in a string we choose the last occured 
            # char and ignore all char before before the repeated char because if we use both
            # we get duplicate substrings
            prev_idx = arr[idx]
            # count substrings where the current character adds a new character
            res += (i - prev_idx) * (n - i)
            # update the last seen index of the current character
            arr[idx] = i
        return res

ans = Solution().appealSum("abbca")
print(ans)