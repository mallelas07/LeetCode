#include <stdlib.h>
#include <limits.h>

#define INF 1000000005

int cmp(const void* a, const void* b) {
    int x = *(const int*)a;
    int y = *(const int*)b;
    return (x > y) - (x < y);
}

// Returns the smallest element in arr[0..size-1] strictly greater than target, or INF if none
int upperBound(int* arr, int size, int target) {
    int left = 0, right = size;
    while (left < right) {
        int mid = left + (right - left) / 2;
        if (arr[mid] <= target) {
            left = mid + 1;
        } else {
            right = mid;
        }
    }
    return (left < size) ? arr[left] : INF;
}

int makeArrayIncreasing(int* arr1, int arr1Size, int* arr2, int arr2Size) {
    // 1. Sort arr2 and remove duplicates
    qsort(arr2, arr2Size, sizeof(int), cmp);
    int m = 0;
    for (int i = 0; i < arr2Size; i++) {
        if (i == 0 || arr2[i] != arr2[i - 1]) {
            arr2[m++] = arr2[i];
        }
    }

    // dp[k] = minimum possible last value after k replacements
    int maxOps = (arr1Size < m) ? arr1Size : m;
    int* dp = (int*)malloc((maxOps + 1) * sizeof(int));
    int* next_dp = (int*)malloc((maxOps + 1) * sizeof(int));

    for (int k = 0; k <= maxOps; k++) {
        dp[k] = INF;
    }
    dp[0] = -1; // Sentinel smaller than any non-negative array value

    // 2. Process each element of arr1
    for (int i = 0; i < arr1Size; i++) {
        for (int k = 0; k <= maxOps; k++) {
            next_dp[k] = INF;
        }

        int limit = (i < maxOps) ? i : maxOps;
        for (int k = 0; k <= limit; k++) {
            if (dp[k] == INF) continue;

            // Option A: Keep arr1[i] without replacement
            if (arr1[i] > dp[k]) {
                if (arr1[i] < next_dp[k]) {
                    next_dp[k] = arr1[i];
                }
            }

            // Option B: Replace arr1[i] with smallest valid element from arr2
            if (k + 1 <= maxOps) {
                int rep = upperBound(arr2, m, dp[k]);
                if (rep < next_dp[k + 1]) {
                    next_dp[k + 1] = rep;
                }
            }
        }

        // Swap dp and next_dp
        int* temp = dp;
        dp = next_dp;
        next_dp = temp;
    }

    // 3. Find the minimum operations with a valid ending value
    int ans = -1;
    for (int k = 0; k <= maxOps; k++) {
        if (dp[k] != INF) {
            ans = k;
            break;
        }
    }

    free(dp);
    free(next_dp);
    return ans;
}