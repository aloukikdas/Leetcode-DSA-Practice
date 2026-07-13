class Solution(object):
    def findSubstring(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: List[int]
        """
        if not s or not words:
            return []
        word_len=len(words[0])
        word_count=len(words)
        target_map=Counter(words)
        ans=[]
        for i in range(word_len):
            left=i
            right=i
            curr_map=Counter()
            word_found=0
            while right+word_len<=len(s):
                word=s[right:right+word_len]
                right+=word_len
                if word in target_map:
                    curr_map[word]+=1
                    word_found+=1
                    while curr_map[word]>target_map[word]:
                        left_word=s[left:left+word_len]
                        curr_map[left_word]-=1
                        word_found-=1
                        left+=word_len
                    if word_found==word_count:
                        ans.append(left)
                else:
                    curr_map.clear()
                    word_found=0
                    left=right
        return ans