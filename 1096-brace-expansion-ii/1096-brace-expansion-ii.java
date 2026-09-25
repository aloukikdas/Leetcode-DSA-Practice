class Solution {
    public List<String> braceExpansionII(String expression) {
        Stack<Set<String>> curSetStack = new Stack<>();
        Stack<List<Set<String>>> groupsStack = new Stack<>();
        
        Set<String> curSet = new HashSet<>();
        curSet.add("");
        
        List<Set<String>> groups = new ArrayList<>();
        
        for (char c : expression.toCharArray()) {
            if (c == '{') {
                curSetStack.push(curSet);
                groupsStack.push(groups);
                
                curSet = new HashSet<>();
                curSet.add("");
                groups = new ArrayList<>();
                
            } else if (c == '}') {
                groups.add(curSet);
                Set<String> unionSet = new HashSet<>();
                for (Set<String> g : groups) {
                    unionSet.addAll(g);
                }
                Set<String> prevCurSet = curSetStack.pop();
                groups = groupsStack.pop();
                curSet = new HashSet<>();
                for (String p : prevCurSet) {
                    for (String u : unionSet) {
                        curSet.add(p + u);
                    }
                }
                
            } else if (c == ',') {
                groups.add(curSet);
                curSet = new HashSet<>();
                curSet.add("");
                
            } else {
                Set<String> nextSet = new HashSet<>();
                for (String s : curSet) {
                    nextSet.add(s + c);
                }
                curSet = nextSet;
            }
        }
        
        groups.add(curSet);
        Set<String> finalSet = new HashSet<>();
        for (Set<String> g : groups) {
            finalSet.addAll(g);
        }
        
        List<String> result = new ArrayList<>(finalSet);
        Collections.sort(result);
        
        return result;
    }
}