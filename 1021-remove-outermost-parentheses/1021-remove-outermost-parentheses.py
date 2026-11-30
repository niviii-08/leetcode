class Solution(object):
    def removeOuterParentheses(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        strr = ""

        for i in s:
            if i == '(':
                if stack:
                    strr += i
                stack.append(i)

            else:
                stack.pop()
                if stack:
                    strr += i

        return strr
        