class Solution {
    public int maximalRectangle(char[][] matrix) {
        if (matrix == null || matrix.length == 0 || matrix[0].length == 0) {
            return 0;
        }

        int cols = matrix[0].length;
        int[] heights = new int[cols + 1]; // Extra 0 at the end acts as a flush sentinel
        int maxArea = 0;

        for (char[] row : matrix) {
            for (int c = 0; c < cols; c++) {
                heights[c] = (row[c] == '1') ? heights[c] + 1 : 0;
            }

            // Fast array-backed monotonic stack
            int[] stack = new int[cols + 2];
            int top = 0;
            stack[top] = -1;

            for (int i = 0; i <= cols; i++) {
                while (top > 0 && heights[i] < heights[stack[top]]) {
                    int h = heights[stack[top--]];
                    int w = i - stack[top] - 1;
                    maxArea = Math.max(maxArea, h * w);
                }
                stack[++top] = i;
            }
        }

        return maxArea;
    }
}