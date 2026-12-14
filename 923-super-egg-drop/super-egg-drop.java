class Solution {
    public int superEggDrop(int k, int n) {
        int[] dp = new int[k+1];
        int moves = 0;
        while(dp[k]<n){
            moves++;
            for(int eggs = k ; eggs >= 1; eggs --){
                dp[eggs] = 1+ dp[eggs]+dp[eggs - 1];
            }
        }
        return moves;
    }
}