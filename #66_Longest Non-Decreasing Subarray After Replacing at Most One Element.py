from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:

        # Get the size of the array
        n = len(nums)

        # Store the length of the previous non-decreasing subarray
        prevSubarrayLen = 0

        # Pointer to traverse the array
        i = 0

        # Initialize the maximum possible answer
        result = 1

        while i < n:
            j = i

            # Find the longest non-decreasing subarray starting at index i
            while j + 1 < n and nums[j] <= nums[j + 1]:
                j += 1

            # Calculate the length of the current non-decreasing subarray
            length = j - i + 1

            # Case 1: Modify one element to extend the current subarray by 1
            # The maximum length cannot exceed the total array size
            result = max(result, min(length + 1, n))

            # Case 2: Try merging the previous and current subarrays
            if i >= 2:

                # Check if modifying the element before the current subarray
                # allows us to connect the previous and current subarrays
                changeLeft = nums[i - 2] <= nums[i]

                # Check if modifying the first element of the current subarray
                # allows us to connect it with the previous subarray
                changeCurr = (i + 1 < n) and (nums[i - 1] <= nums[i + 1])

                # If either condition is satisfied, merge both subarrays
                if changeLeft or changeCurr:
                    result = max(result, prevSubarrayLen + length)

            # Update the previous subarray length
            prevSubarrayLen = length

            # Move to the beginning of the next subarray
            i = j + 1

        # Return the maximum non-decreasing subarray length
        return result

ans = Solution().longestSubarray([1,2,3,1,2])
print(ans)