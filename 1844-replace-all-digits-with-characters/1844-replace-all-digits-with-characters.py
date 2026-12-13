class Solution:
    def replaceDigits(self, s: str) -> str:
        res = ""
        n = len(s)

        for i in range(n):
            if s[i].isdigit() and i > 0:
                res += chr(ord(s[i-1]) + int(s[i]))
            else:
                res += s[i]
        
        return res
