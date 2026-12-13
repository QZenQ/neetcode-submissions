class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            print(char)
            
            if char == ')':
                if len(stack) == 0: return False
                res = stack.pop()
                if res != '(':
                    return False
            elif char == ']':
                if len(stack) == 0: return False
                res = stack.pop()
                print('a')
                if res != '[':
                    return False
            elif char == '}':
                if len(stack) == 0: return False
                res = stack.pop()
                if res != '{':
                    return False           
            else:
                stack.append(char)

        
        if len(stack) != 0 : return False

        return True