class Solution(object):
    def braceExpansionII(self, expression):
        """
        :type expression: str
        :rtype: List[str]
        """
        stack = []
        cur_set = {""}
        groups = []
        
        for char in expression:
            if char == '{':
                stack.append((cur_set, groups))
                cur_set = {""}
                groups = []
                
            elif char == '}':
                groups.append(cur_set)
                union_set = set()
                for g in groups:
                    union_set.update(g)
                prev_cur_set, prev_groups = stack.pop()
                cur_set = set(p + u for p in prev_cur_set for u in union_set)
                groups = prev_groups
                
            elif char == ',':
                groups.append(cur_set)
                cur_set = {""}
                
            else:
                cur_set = set(s + char for s in cur_set)
        groups.append(cur_set)
        final_set = set()
        for g in groups:
            final_set.update(g)
            
        return sorted(list(final_set))