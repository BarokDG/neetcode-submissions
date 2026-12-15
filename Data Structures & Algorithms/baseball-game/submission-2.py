class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for i in range(len(operations)):
            op = operations[i]

            match op:
                case "+":
                    stack.append(stack[-1] + stack[-2])
                case "C":
                    stack.pop()
                case "D":
                    stack.append(2 * stack[-1])
                case _:
                    stack.append(int(op))
        
        return sum(stack)