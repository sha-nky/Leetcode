from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # freq = Counter(s)
        # count = list(freq.items())

        # count.sort(key=lambda x: x[1])
        # n = len(count) - k
        
        # res = 0
        # for i in range(n):
        #     res += count[i][1]
        
        # return res


        freq = Counter(s)
        return sum(sorted(freq.values(), reverse=True)[k:])
