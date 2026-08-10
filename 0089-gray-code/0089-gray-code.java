import java.util.ArrayList;
import java.util.List;

class Solution {
    public List<Integer> grayCode(int n) {
        List<Integer> seq = new ArrayList<>();
        seq.add(0);
        for (int i = 0; i < n; i++) {
            int adder = 1 << i;
            int currentSize = seq.size();
            for (int j = currentSize - 1; j >= 0; j--) {
                int mirroredValue = seq.get(j);
                seq.add(mirroredValue + adder);
            }
        }
        return seq;
    }
}