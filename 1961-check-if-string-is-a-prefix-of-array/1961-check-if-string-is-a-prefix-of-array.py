class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        f = ""

        for string in words:
            f += string
            if f == s:
                return True
            
            if len(f) > len(s):
                return False
        
        return False
