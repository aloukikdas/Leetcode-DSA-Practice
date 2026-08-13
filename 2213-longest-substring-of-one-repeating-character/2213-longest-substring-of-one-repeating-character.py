class Solution(object):
    def longestRepeating(self, s, queryCharacters, queryIndices):
        """
        :type s: str
        :type queryCharacters: str
        :type queryIndices: List[int]
        :rtype: List[int]
        """
        n = len(s)
        tree_max = [0] * (4 * n)
        tree_pref = [0] * (4 * n)
        tree_suff = [0] * (4 * n)
        tree_pref_c = [''] * (4 * n)
        tree_suff_c = [''] * (4 * n)
        tree_size = [0] * (4 * n)
        def push_up(node):
            left = 2 * node
            right = 2 * node + 1
            tree_size[node] = tree_size[left] + tree_size[right]
            tree_pref_c[node] = tree_pref_c[left]
            tree_suff_c[node] = tree_suff_c[right]
            tree_pref[node] = tree_pref[left]
            if tree_pref[left] == tree_size[left] and tree_suff_c[left] == tree_pref_c[right]:
                tree_pref[node] += tree_pref[right]
            tree_suff[node] = tree_suff[right]
            if tree_suff[right] == tree_size[right] and tree_suff_c[left] == tree_pref_c[right]:
                tree_suff[node] += tree_suff[left]
            tree_max[node] = max(tree_max[left], tree_max[right])
            if tree_suff_c[left] == tree_pref_c[right]:
                tree_max[node] = max(tree_max[node], tree_suff[left] + tree_pref[right])
        def build(node, start, end):
            if start == end:
                tree_max[node] = 1
                tree_pref[node] = 1
                tree_suff[node] = 1
                tree_pref_c[node] = s[start]
                tree_suff_c[node] = s[start]
                tree_size[node] = 1
                return
            mid = (start + end) // 2
            build(2 * node, start, mid)
            build(2 * node + 1, mid + 1, end)
            push_up(node)
        def update(node, start, end, idx, val):
            if start == end:
                tree_pref_c[node] = val
                tree_suff_c[node] = val
                return
            mid = (start + end) // 2
            if idx <= mid:
                update(2 * node, start, mid, idx, val)
            else:
                update(2 * node + 1, mid + 1, end, idx, val)
            push_up(node)
        build(1, 0, n - 1)
        ans = []        
        for i in range(len(queryIndices)):
            update(1, 0, n - 1, queryIndices[i], queryCharacters[i])
            ans.append(tree_max[1])
        return ans