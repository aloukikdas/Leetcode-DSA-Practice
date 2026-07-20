class Solution {
    public boolean isMatch(String s, String p) {
        int S=s.length();
        int P=p.length();
        int si=0;
        int pi=0;
        int star=-1;
        int match=0;
        while (si<S){
            if (pi<P && (p.charAt(pi)=='?' || p.charAt(pi)==s.charAt(si))){
                si++;
                pi++;
            }
            else if (pi<P && p.charAt(pi)=='*'){
                star=pi;
                match=si;
                pi++;
            }
            else if (star!=-1){
                pi=star+1;
                match++;
                si=match;
            }
            else{return false;}
        }
        while (pi<P && p.charAt(pi)=='*'){
            pi++;
        }
        return pi==P;
    }
}