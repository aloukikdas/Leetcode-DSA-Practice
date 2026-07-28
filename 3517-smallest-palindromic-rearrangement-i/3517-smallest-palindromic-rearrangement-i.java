class Solution {
    public String smallestPalindrome(String s) {
        int[] counts=new int[26];
        for (char c:s.toCharArray()){
            counts[c-'a']++;
        }
        StringBuilder left=new StringBuilder();
        String mid="";
        for (int i=0;i<26;i++){
            if (counts[i]>0){
                char c=(char)(i+'a');
                if (counts[i]%2!=0){
                    mid=String.valueOf(c);
                }
                int halflen=counts[i]/2;
                for (int j=0;j<halflen;j++){
                    left.append(c);
                }
            }
        }
        String left_str=left.toString();
        String right_str=left.reverse().toString();
        return left_str+mid+right_str;
    }
}