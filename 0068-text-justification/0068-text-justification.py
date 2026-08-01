class Solution(object):
    def fullJustify(self, words, maxWidth):
        """
        :type words: List[str]
        :type maxWidth: int
        :rtype: List[str]
        """
        ans = []
        curr_line = []
        curr_len = 0
        for word in words:
            if curr_len + len(word) + len(curr_line) > maxWidth:
                spaces_to_distribute = maxWidth - curr_len
                gaps = len(curr_line) - 1
                if gaps == 0:
                    ans.append(curr_line[0] + " " * spaces_to_distribute)
                else:
                    base_spaces = spaces_to_distribute // gaps
                    extra_spaces = spaces_to_distribute % gaps
                    line_str = ""
                    for i in range(gaps):
                        line_str += curr_line[i]
                        if i < extra_spaces:
                            line_str += " " * (base_spaces + 1)
                        else:
                            line_str += " " * base_spaces
                    line_str += curr_line[-1]
                    ans.append(line_str)
                curr_line = []
                curr_len = 0
            curr_line.append(word)
            curr_len += len(word)
        last_line = " ".join(curr_line)
        padding_needed = maxWidth - len(last_line)
        ans.append(last_line + " " * padding_needed)
        return ans