class Solution {
    int ans = 0;

    void dfs(TreeNode* node, int l, int r) {
        if (!node) return;
        ans = max({ans, l, r});
        dfs(node->left, r + 1, 0);
        dfs(node->right, 0, l + 1);
    }

public:
    int longestZigZag(TreeNode* root) {
        dfs(root, 0, 0);
        return ans;
    }
};