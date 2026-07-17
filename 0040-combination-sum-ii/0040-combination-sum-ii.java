class Solution {
    public List<List<Integer>> combinationSum2(int[] candidates, int target) {
        List<List<Integer>> ans = new ArrayList<>();
        Arrays.sort(candidates);
        backtrack(ans, new ArrayList<>(), candidates, target, 0);
        return ans;
    }
    private void backtrack(List<List<Integer>> ans, List<Integer> currentCombo, int[] candidates, int currentTarget, int startIdx) {
        if (currentTarget == 0) {
            ans.add(new ArrayList<>(currentCombo));
            return;
        }
        if (currentTarget < 0) {
            return;
        }
        for (int i = startIdx; i < candidates.length; i++) {
            if (i > startIdx && candidates[i] == candidates[i - 1]) {
                continue;
            }
            currentCombo.add(candidates[i]);
            backtrack(ans, currentCombo, candidates, currentTarget - candidates[i], i + 1);
            currentCombo.remove(currentCombo.size() - 1);
        }
    }
}