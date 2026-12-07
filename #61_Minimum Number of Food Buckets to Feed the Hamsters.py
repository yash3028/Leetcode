class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        i,cnt = 0,0
        while i < n:
            # if current index is a ham then check if next index is a empty to place food
            # if its empty we can place food then move index +3 as the food placed in index i+1 will be 
            # adjacent to i+2 so if it has a ham then the food in i+1 index can be used
            if hamsters[i]=="H":
                if i+1<n and hamsters[i+1]==".":
                    cnt+=1
                    i+=3
                # if we place food on a index and moved to third index if its a ham then the prev 
                # index may be empty or ham if its empty we have to place food 
                elif i-1>=0 and hamsters[i-1]==".":
                    cnt+=1
                    i+=1
                else:
                    return -1
            else:
                i+=1
        return cnt
ans = Solution().minimumBuckets("H..H")
print(ans)