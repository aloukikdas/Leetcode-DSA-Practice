class Solution {
    public String shortestBeautifulSubstring(String s, int k) {
        String res="";
        int n=s.length();
        for (int i=0;i<n;i++){
            int count=0;
            for (int j=i;j<n;j++){
                if (s.charAt(j)=='1'){count++;}
                if (count==k){
                    String can=s.substring(i,j+1);
                    if (res.equals("")){res=can;}
                    else if(res.length()>can.length()){res=can;}
                    else if(res.length()==can.length()){
                        if (can.compareTo(res)<0){
                            res=can;
                        }
                    }
                    break;
                }
            }
        }
        return res;
    }
}