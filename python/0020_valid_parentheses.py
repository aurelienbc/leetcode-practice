# LeetCode 20 — Valid Parentheses (Easy)
# Approach: Stack (LIFO) with a hash map mapping closing brackets to opening brackets
# Complexity: Time O(n) | Space O(n)

class Solution:
    def isValid(self, s: str) -> bool:
        bracket_map = {')': '(', '}': '{', ']': '['}
        stack = []

        for char in s:
            if char in bracket_map:
                top_element = stack.pop() if stack else '#'

                if bracket_map[char] != top_element:
                    return False
            else:
                stack.append(char)

        return len(stack) == 0