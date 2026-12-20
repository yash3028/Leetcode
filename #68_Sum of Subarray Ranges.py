class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0
        n = len(nums)

        # left end
        for i in range(n):  
            mini, maxi = nums[i], nums[i]

             # right end of subarray
            for j in range(i, n): 
                mini = min(mini, nums[j])
                maxi = max(maxi, nums[j])
                # For each inner loop iteration, we consider that iteration as one subarray and find its range.
                # For the next iteration, we don't need to traverse each element in that subarray again because
                ans += (maxi - mini)
        return ans

ans = Solution().subArrayRanges([1,2,3])
print(ans)