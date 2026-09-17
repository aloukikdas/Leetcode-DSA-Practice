class Solution {
    public boolean canFinish(int n, int[][] pre) {
        List<List<Integer>> adj=new ArrayList<>(n);
        for (int i=0;i<n;i++){
            adj.add(new ArrayList<>());
        }
        int[] inDegree=new int[n];
        for (int[] p:pre){
            int des=p[0];
            int src=p[1];
            adj.get(src).add(des);
            inDegree[des]++;
        }
        Queue<Integer> queue=new ArrayDeque<>();
        for (int i=0;i<n;i++){
            if (inDegree[i]==0){
                queue.offer(i);
            }
        }
        int processed=0;
        while (!queue.isEmpty()){
            int curr=queue.poll();
            processed++;
            for (int neigh:adj.get(curr)){
                inDegree[neigh]--;
                if (inDegree[neigh]==0){
                    queue.offer(neigh);
                }
            }
        }
        return processed==n;
    }
}