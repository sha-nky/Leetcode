class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first, second = 0, 0

        for n in nums:
            if abs(n) > first:
                second = first
                first = abs(n)
            
            elif abs(n) > second:
                second = abs(n)
        
        return first * second * 100000
