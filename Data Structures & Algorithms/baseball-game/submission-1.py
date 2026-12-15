class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        total = 0

        for i in range(len(operations)):
            op = operations[i]

            match op:
                case "+":
                    val = stack[-1] + stack[-2]
                    stack.append(val)
                    total += val
                case "C":
                    total -= stack.pop()
                case "D":
                    double = 2 * stack[-1]
                    stack.append(double)
                    total += double
                case _:
                    stack.append(int(op))
                    total += int(op)
        
        return total