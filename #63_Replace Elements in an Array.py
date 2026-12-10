from typing import List


class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        mp = {}

        # Store each element index in the hash map
        for i in range(len(nums)):
            mp[nums[i]] = i

        # Process all replacement operations
        for oldVal, newVal in operations:
            # Find the index of the element to be replaced
            idx = mp[oldVal]

            # Update the hash map with the new element
            del mp[oldVal]
            mp[newVal] = idx

            # Replace the element directly in the array
            nums[idx] = newVal

        return nums
ans = Solution().arrayChange([1,2,4,6],[[1,3],[4,7],[6,1]])
print(ans)