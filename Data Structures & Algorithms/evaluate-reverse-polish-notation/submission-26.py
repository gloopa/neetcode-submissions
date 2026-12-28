class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = [] 

        operations = set('+-*/')

        

        for i, token in enumerate(tokens):

            if token in operations:
                first = stack.pop()
                second = stack.pop()
                if token == "+":
                    stack.append(second + first) 
                elif token == "*":
                    stack.append(second * first)
                elif token == "-":
                    stack.append(second - first)
                else:
                    stack.append(int(second / first))
            else:
                stack.append(int(token))
        
        return stack[0]