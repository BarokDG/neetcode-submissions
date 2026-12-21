class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        temp = ''

        for i in range(len(s)):
            if s[i].isdigit():
                if temp and not temp[-1].isdigit():
                    stack.append(temp)
                    temp = s[i]
                else:
                    temp += s[i]
            elif s[i] == '[':
                stack.append(temp)
                temp = ''
            elif s[i] == ']':
                while not stack[-1].isdigit():
                    temp = stack.pop() + temp
                
                temp = int(stack.pop()) * temp
                stack.append(temp)
                temp = ''
            else:
                temp += s[i]
        
        if temp:
            stack.append(temp)
        
        return "".join(stack)




                
        