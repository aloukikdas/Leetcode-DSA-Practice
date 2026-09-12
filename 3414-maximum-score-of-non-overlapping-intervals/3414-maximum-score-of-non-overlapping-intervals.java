import java.util.*;

class Solution {
    class State {
        long weight;
        List<Integer> indices;
        State(long weight, List<Integer> indices) {
            this.weight = weight;
            this.indices = indices;
        }
    }
    public int[] maximumWeight(List<List<Integer>> intervals) {
        int n = intervals.size();
        int[][] arr = new int[n][4];
        for (int i = 0; i < n; i++) {
            arr[i][0] = intervals.get(i).get(0);
            arr[i][1] = intervals.get(i).get(1);
            arr[i][2] = intervals.get(i).get(2);
            arr[i][3] = i;
        }
        Arrays.sort(arr, (a, b) -> Integer.compare(a[0], b[0]));
        int[] nextValid = new int[n];
        for (int i = 0; i < n; i++) {
            nextValid[i] = findNextInterval(arr, arr[i][1]);
        }
        State[][] dp = new State[n + 1][5];
        for (int i = 0; i <= n; i++) {
            for (int c = 0; c <= 4; c++) {
                dp[i][c] = new State(0L, new ArrayList<>());
            }
        }
        for (int i = n - 1; i >= 0; i--) {
            for (int c = 1; c <= 4; c++) {
                State skip = dp[i + 1][c];
                State nextState = dp[nextValid[i]][c - 1];
                long takeWeight = nextState.weight + arr[i][2];
                List<Integer> takeIdx = new ArrayList<>(nextState.indices);
                takeIdx.add(arr[i][3]);
                Collections.sort(takeIdx); 
                if (takeWeight > skip.weight) {
                    dp[i][c] = new State(takeWeight, takeIdx);
                } else if (takeWeight < skip.weight) {
                    dp[i][c] = skip;
                } else {
                    if (isLexicographicallySmaller(takeIdx, skip.indices)) {
                        dp[i][c] = new State(takeWeight, takeIdx);
                    } else {
                        dp[i][c] = skip;
                    }
                }
            }
        }
        List<Integer> best = dp[0][4].indices;
        int[] res = new int[best.size()];
        for (int i = 0; i < best.size(); i++) {
            res[i] = best.get(i);
        }
        return res;
    }
    private int findNextInterval(int[][] arr, int targetEnd) {
        int left = 0, right = arr.length;
        while (left < right) {
            int mid = left + (right - left) / 2;
            if (arr[mid][0] > targetEnd) {
                right = mid;
            } else {
                left = mid + 1;
            }
        }
        return left;
    }
    private boolean isLexicographicallySmaller(List<Integer> a, List<Integer> b) {
        int len = Math.min(a.size(), b.size());
        for (int i = 0; i < len; i++) {
            if (!a.get(i).equals(b.get(i))) {
                return a.get(i) < b.get(i);
            }
        }
        return a.size() < b.size();
    }
}