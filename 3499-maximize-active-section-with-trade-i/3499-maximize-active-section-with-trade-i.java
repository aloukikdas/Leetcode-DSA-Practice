class Solution {
    public int maxActiveSectionsAfterTrade(String s) {
        int totalOnes = 0;
        for (char c : s.toCharArray()) {
            if (c == '1') totalOnes++;
        }
        String t = "1" + s + "1";
        List<Integer> O = new ArrayList<>();
        List<Integer> Z = new ArrayList<>();
        int count = 1;
        for (int i = 1; i < t.length(); i++) {
            if (t.charAt(i) == t.charAt(i-1)) {
                count++;
            } else {
                if (t.charAt(i-1) == '1') {
                    O.add(count);
                } else {
                    Z.add(count);
                }
                count = 1;
            }
        }
        O.add(count);
        int k = Z.size();
        if (k < 2) {
            return totalOnes;
        }
        int[][] sortedZ = new int[k][2];
        for (int i = 0; i < k; i++) {
            sortedZ[i][0] = Z.get(i);
            sortedZ[i][1] = i;
        }
        Arrays.sort(sortedZ, (a, b) -> Integer.compare(b[0], a[0]));
        int maxGain = 0;
        for (int i = 0; i < k - 1; i++) {
            int gainMerged = Z.get(i) + Z.get(i+1);
            int gainIndependent = Integer.MIN_VALUE;
            for (int[] pair : sortedZ) {
                int val = pair[0];
                int idx = pair[1];
                if (idx != i && idx != i + 1) {
                    gainIndependent = val - O.get(i+1);
                    break;
                }
            }
            int currentGain = Math.max(gainMerged, gainIndependent);
            maxGain = Math.max(maxGain, currentGain);
        }
        return totalOnes + maxGain;
    }
}