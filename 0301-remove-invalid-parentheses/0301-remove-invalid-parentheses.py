class Solution(object):
    def removeInvalidParentheses(self, s):
        """
        :type s: str
        :rtype: List[str]
        """
        rem_l = 0
        rem_r = 0
        for char in s:
            if char == '(':
                rem_l += 1
            elif char == ')':
                if rem_l > 0:
                    rem_l -= 1
                else:
                    rem_r += 1
        res = []
        def is_valid(string):
            balance = 0
            for char in string:
                if char == '(':
                    balance += 1
                elif char == ')':
                    balance -= 1
                    if balance < 0:
                        return False
            return balance == 0
        def dfs(index, l_count, r_count, current_chars):
            if l_count == 0 and r_count == 0:
                candidate = "".join(current_chars) + s[index:]
                if is_valid(candidate):
                    res.append(candidate)
                return
            for i in xrange(index, len(s)):
                if i > index and s[i] == s[i - 1]:
                    current_chars.append(s[i])
                    continue
                if s[i] == '(' and l_count > 0:
                    dfs(i + 1, l_count - 1, r_count, current_chars)
                elif s[i] == ')' and r_count > 0:
                    dfs(i + 1, l_count, r_count - 1, current_chars)
                current_chars.append(s[i])
            for _ in xrange(index, len(s)):
                current_chars.pop()

        dfs(0, rem_l, rem_r, [])
        return res