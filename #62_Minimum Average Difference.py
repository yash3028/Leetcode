class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        # Calculate the sum of all elements
        total = sum(nums)  
        # store the prefix sum
        left = 0  
        # track the minimum average difference
        min_diff = float('inf')  
        ans = 0  
        for i in range(n):
            # add current element to the left sum
            left += nums[i]  
            # calculate left subarray average
            left_avg = left // (i + 1)  

            # right average when no elements remain
            right_avg = 0  
            if i != n - 1:
                # calculate right subarray average
                right_avg = (total - left) // (n - i - 1)  

            diff = abs(left_avg - right_avg)  

            if diff < min_diff:
                # update minimum difference
                min_diff = diff  
                # store the current index
                ans = i  

        return ans  
ans = Solution().minimumAverageDifference( [2,5,3,9,5,3])
print(ans)