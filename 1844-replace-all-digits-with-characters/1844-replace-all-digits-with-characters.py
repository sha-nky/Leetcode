class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        res = []

        for i in range(n):
            if s[i].isdigit() and i > 0:
                res.append(chr(ord(s[i-1]) + int(s[i])))
            else:
                res.append(s[i])
        
        return ''.join(res)
