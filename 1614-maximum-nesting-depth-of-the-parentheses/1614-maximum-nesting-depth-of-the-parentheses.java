class Solution {
    public int maxDepth(String s) {
        int currdepth=0;
        int maxdepth=0;
        for (char ch:s.toCharArray()){
            if (ch=='('){
                currdepth++;
                if (currdepth>maxdepth){
                    maxdepth=currdepth;
                }
            }
            else if (ch==')'){
                currdepth--;    
            }
        }
        return maxdepth;
    }
}