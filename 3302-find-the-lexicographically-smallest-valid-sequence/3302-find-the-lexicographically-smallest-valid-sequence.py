class Solution(object):
    def validSequence(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: List[int]
        """
        n = len(word1)
        m = len(word2)
        suf = [0] * (n + 1)
        p2 = m - 1
        for j in range(n - 1, -1, -1):
            if p2 >= 0 and word1[j] == word2[p2]:
                suf[j] = suf[j + 1] + 1
                p2 -= 1
            else:
                suf[j] = suf[j + 1]
        seq = []
        i = 0
        skipped = False
        for j in range(n):
            if i == m:
                break
            if word1[j] == word2[i]:
                seq.append(j)
                i += 1
            elif not skipped and suf[j + 1] >= m - 1 - i:
                seq.append(j)
                i += 1
                skipped = True
        if len(seq) == m:
            return seq
        return []