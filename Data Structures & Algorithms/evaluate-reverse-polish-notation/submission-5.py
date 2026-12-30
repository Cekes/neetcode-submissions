class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token not in "+-*/":
                stack.append(int(token))
            else:
                operand_1 = stack.pop()
                operand_2 = stack.pop()

                if token == "+":
                    stack.append(operand_2 + operand_1)
                elif token == "-":
                    stack.append(operand_2 - operand_1)
                elif token == "*":
                    stack.append(operand_2 * operand_1)
                else:
                    if operand_1 * operand_2 >= 0:
                        stack.append(operand_2 // operand_1)
                    else:
                        stack.append(-(abs(operand_2) // abs(operand_1)))

        
        return stack[0]
        

