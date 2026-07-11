class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        if numRows==1 or numRows>=len(s):
            return s
        row=['']*numRows
        i=0
        step=1
        for char in s:
            row[i]+=char
            if i==0:
                step=1
            elif i==numRows-1:
                step=-1
            i+=step
        return ''.join(row)
        