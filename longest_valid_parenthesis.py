# Problem : Find length of longest valid parenthesis substring

# Example
# 1. Input: s = "(()" Output: 2
# 2. Input: s = ")()())" Output: 4
# 3. Input: s = "" Output: 0

# Constraints:
# 0 <= s.length <= 3 * 104
# s[i] is '(', or ')'.

# Solution:

# The stack is used to track indices of (. 
# So whenever we hit a ), 
# we pop the pair from stack and update the length of valid substring.

class Solution:
    def findLength(s):

        mx = 0
        stack=[-1] # initialize with a start index

        for i in range(len(s)):
            if s[i] == '(':
                stack.append(i)
            else:
                stack.pop()
                if not stack: # if popped -1, add a new start index
                    stack.append(i)
                else:
                    mx = max(mx, i-stack[-1]) 
        return mx

obj = Solution.findLength(")()())")
print(obj)
        