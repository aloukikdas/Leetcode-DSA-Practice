class Solution {
    public int maxProduct(int n) {
        int firstHigh=0;
        int secondHigh=0;
        while (n>0){
            int d=n%10;
            n/=10;
            if (d>firstHigh){
                secondHigh=firstHigh;
                firstHigh=d;
            }
            else if (d>secondHigh){
                secondHigh=d;
            }
        }
        return firstHigh*secondHigh;
    }
}