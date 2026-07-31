class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        res = 0
        for i in range(len(tokens)):
            if tokens[i]  in ("+","-","*","/"):
                a = stack.pop()
                b = stack.pop()
                res = self.calResult(tokens[i],int(b),int(a))
                stack.append(res)
            else:
                stack.append(tokens[i])
        return int(stack[0])
            
    #
    def calResult(self,operand,val1,val2):

        if operand == "+":
            return (val1+val2)
        if operand == "-":
            return (val1-val2)
        if operand == "*":
            return (val1*val2)
        if operand == "/":
            return int(val1/val2)