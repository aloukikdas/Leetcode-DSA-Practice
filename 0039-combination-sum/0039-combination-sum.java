class Solution {
    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        List<List<Integer>> ans = new ArrayList<>();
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
            currentCombo.add(candidates[i]);
            backtrack(ans, currentCombo, candidates, currentTarget - candidates[i], i);
            currentCombo.remove(currentCombo.size() - 1);
        }
    }
}