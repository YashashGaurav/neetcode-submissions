from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()
        for char in s:
            if char in "({[":
                stack.append(char)
            elif len(stack) == 0:
                return False
            elif char == ")":
                if stack.pop() != "(":
                    return False
            elif char == "]":
                if stack.pop() != "[":
                    return False
            elif char == "}":
                if stack.pop() != "{":
                    return False

        return len(stack) == 0
