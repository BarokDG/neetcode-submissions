class Solution:
    def simplifyPath(self, path: str) -> str:
        root = '/'
        stack = []

        split_path = path.split('/')
        for i in range(len(split_path)):
            p = split_path[i]
            if not p or p == '.':
                continue
            
            if p == '..':
                if stack: stack.pop()
            else:
                stack.append(p)
        
        for i in range(len(stack)):
            root += stack[i]
            if i < len(stack) - 1:
                root += '/'

        return root