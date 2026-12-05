class Solution:
    def resultingString(self, s: str) -> str:
        # stack = []

        # for char in s:
        #     if not stack:
        #         stack.append(char)
        #     else:
        #         if (char == 'a' and stack[-1] == 'z') or (char == 'z' and stack[-1] =='a') or (abs(ord(stack[-1]) - ord(char)) == 1):
        #             stack.pop()
        #         else:
        #             stack.append(char)
        
        # return ''.join(stack)


        stack = []

        for char in s:
            if stack and (ord(char) - ord(stack[-1])) % 26 in (1, 25):
                stack.pop()
            else:
                stack.append(char)
        
        return ''.join(stack)
