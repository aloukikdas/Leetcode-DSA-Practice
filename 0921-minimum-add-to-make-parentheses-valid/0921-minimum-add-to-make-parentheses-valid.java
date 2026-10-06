class Solution {
    public int minAddToMakeValid(String s) {
        int oopen=0;
        int count=0;
        for (int i=0;i<s.length();i++){
            if (s.charAt(i)=='('){
                oopen+=1;
            }
            else{
                if (oopen>0){
                    oopen-=1;
                }
                else{count+=1;}
            }
        }
        return count+oopen;
    }
}