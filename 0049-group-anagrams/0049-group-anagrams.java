class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        Map<String,List<String>> group=new HashMap<>();
        for (String word:strs){
            char[] chars=word.toCharArray();
            Arrays.sort(chars);
            String key=new String(chars);
            if (!group.containsKey(key)){
                group.put(key,new ArrayList<>());
            }
            group.get(key).add(word);
        }
        return new ArrayList<>(group.values());
    }
}