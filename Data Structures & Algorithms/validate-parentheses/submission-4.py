class Solution:
    def isValid(self, s: str) -> bool:
        #s = '[{()}]'
        #st = '[{('

        stack = []

        for ch in s:
            if ch in ['(', '[', '{']:
                stack.append(ch)
            else:
                if not stack:
                    return False
                para = stack.pop()
                if ch == ')' and para != '(':
                    return False
                elif ch == ']' and para != '[':
                    return False
                elif ch == '}' and para != '{':
                    return False

        return len(stack) == 0

        