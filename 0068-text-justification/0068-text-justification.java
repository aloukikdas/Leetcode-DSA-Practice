class Solution {
    public List<String> fullJustify(String[] words, int maxWidth) {
        List<String> ans = new ArrayList<>();
        List<String> currLine = new ArrayList<>();
        int currLen = 0;
        for (String word : words) {
            if (currLen + word.length() + currLine.size() > maxWidth) {
                int spacesToDistribute = maxWidth - currLen;
                int gaps = currLine.size() - 1;
                StringBuilder sb = new StringBuilder();
                if (gaps == 0) {
                    sb.append(currLine.get(0));
                    for (int i = 0; i < spacesToDistribute; i++) sb.append(" ");
                } else {
                    int baseSpaces = spacesToDistribute / gaps;
                    int extraSpaces = spacesToDistribute % gaps;
                    for (int i = 0; i < gaps; i++) {
                        sb.append(currLine.get(i));
                        int spacesToAdd = baseSpaces + (i < extraSpaces ? 1 : 0);
                        for (int j = 0; j < spacesToAdd; j++) {
                            sb.append(" ");
                        }
                    }
                    sb.append(currLine.get(gaps));
                }
                ans.add(sb.toString());
                currLine.clear();
                currLen = 0;
            }
            currLine.add(word);
            currLen += word.length();
        }
        StringBuilder lastLine = new StringBuilder();
        for (int i = 0; i < currLine.size(); i++) {
            lastLine.append(currLine.get(i));
            if (i != currLine.size() - 1) {
                lastLine.append(" ");
            }
        }
        int padding = maxWidth - lastLine.length();
        for (int i = 0; i < padding; i++) {
            lastLine.append(" ");
        }
        ans.add(lastLine.toString());
        return ans;
    }
}