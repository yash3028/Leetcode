class Solution:
    def shift(self,c,x):
        ans = ord(c) + int(x)
        return chr(ans)

    def replaceDigits(self, s: str) -> str:
        ans = []
        j = 1
        for i in range(0,len(s),2):
            print(i)
            ans.append(s[i])
            if i+1<len(s):
                res = self.shift(s[i],s[j])
                ans.append(res)
            j = j + 2
            print(ans)
        return "".join(ans)
ans = Solution().replaceDigits("a1c1e1")
print(ans)