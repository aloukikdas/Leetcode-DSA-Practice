class Solution {
    public int lengthOfLastWord(String s) {
        String[] L=s.trim().split(" ");
        return L[L.length-1].length();
    }
}