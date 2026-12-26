class Solution:
    def isValid(self, s: str) -> bool:
        brackets_dict = {
            '}': '{',
            ']': '[',
            ')': '(',
        }
        stack = []
        for char in s:
            if char in brackets_dict.values():
                stack.append(char)
            else:
                if stack and stack[-1] == brackets_dict[char]:
                    stack.pop()
                else:
                    return False
        
        return len(stack) == 0