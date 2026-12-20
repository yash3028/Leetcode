# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def isBadVersion(self,version:int) -> bool:
        return version==3 

    def firstBadVersion(self, n: int) -> int:

        def find(l:int,r:int)-> int:
            if l==r:
                return l

            m = (l+r)//2

            if self.isBadVersion(m):
                return find(l,m)

            return find(m+1,r)
        
        return find(1,n)

ans = Solution().firstBadVersion(5)
print(ans)
            
        