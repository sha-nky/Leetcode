class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        tot = sum(nums)

        s = 0
        res = 0
        track = float("inf")

        for i in range(n):
            s += nums[i]

            left_avg = s // (i+1)
            right_avg = (tot-s) // (n-i-1) if i < n-1 else 0

            curr = abs(left_avg - right_avg)

            if curr < track:
                res = i
                track = curr
        
        return res
