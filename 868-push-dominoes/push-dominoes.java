class Solution {
    public String pushDominoes(String dominoes) {
        char[] arr = dominoes.toCharArray();
        int n = arr.length;
        int left = -1; // Virtual 'L' sentinel at index -1

        for (int right = 0; right <= n; right++) {
            // Virtual 'R' sentinel at index n
            char rightChar = (right == n) ? 'R' : arr[right];
            if (rightChar == '.') {
                continue;
            }

            char leftChar = (left == -1) ? 'L' : arr[left];

            if (leftChar == rightChar) {
                for (int k = left + 1; k < right; k++) {
                    arr[k] = leftChar;
                }
            } else if (leftChar == 'R' && rightChar == 'L') {
                int lPtr = left + 1;
                int rPtr = right - 1;
                while (lPtr < rPtr) {
                    arr[lPtr++] = 'R';
                    arr[rPtr--] = 'L';
                }
            }

            left = right;
        }

        return new String(arr);
    }
}