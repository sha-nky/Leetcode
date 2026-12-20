class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0

        for l, first in enumerate(nums):
            mini = maxi = first
            for r in range(l + 1, len(nums)):
                mini = min(mini, nums[r])
                maxi = max(maxi, nums[r])
                ans += maxi - mini
        
        return ans
