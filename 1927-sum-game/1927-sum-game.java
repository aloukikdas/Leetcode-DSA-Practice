class Solution {
    public boolean sumGame(String num) {
        int n = num.length();
        int half = n / 2;
        
        int leftSum = 0, rightSum = 0;
        int leftQ = 0, rightQ = 0;
        
        // Process the first half
        for (int i = 0; i < half; i++) {
            char ch = num.charAt(i);
            if (ch == '?') {
                leftQ++;
            } else {
                leftSum += ch - '0';
            }
        }
        
        // Process the second half
        for (int i = half; i < n; i++) {
            char ch = num.charAt(i);
            if (ch == '?') {
                rightQ++;
            } else {
                rightSum += ch - '0';
            }
        }
        
        // If there's an odd number of turns, Alice always gets the final say
        if ((leftQ + rightQ) % 2 != 0) {
            return true; 
        }
        
        // Bob's win condition: The initial score difference exactly offsets the guaranteed pairing growth
        if ((leftSum - rightSum) * 2 == (rightQ - leftQ) * 9) {
            return false; 
        }
        return true;
    }
}