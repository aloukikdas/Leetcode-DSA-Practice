class Solution {
    public String maxSumOfSquares(int num, int sum) {
        if (sum > 9L * num) { 
            return "";
        }
        int nines = sum / 9;
        int rem = sum % 9;
        StringBuilder ans = new StringBuilder(num);
        for (int i = 0; i < nines; i++) {
            ans.append('9');
        }
        if (rem > 0) {
            ans.append(rem);
        }
        int zeros = num - ans.length();
        for (int i = 0; i < zeros; i++) {
            ans.append('0');
        }
        return ans.toString();
    }
}
