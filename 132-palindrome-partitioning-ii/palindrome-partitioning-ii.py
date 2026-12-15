class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        if n <= 1:
            return 0

        # cuts[i] = minimum cuts needed for prefix s[:i + 1]
        # Worst case: cut after every character -> i cuts
        cuts = list(range(n))

        def expand(left: int, right: int) -> None:
            while left >= 0 and right < n and s[left] == s[right]:
                if left == 0:
                    # Entire prefix s[:right + 1] is a palindrome -> 0 cuts needed
                    cuts[right] = 0
                else:
                    # Cut right before `left`, plus palindrome s[left:right + 1]
                    cuts[right] = min(cuts[right], cuts[left - 1] + 1)
                left -= 1
                right += 1

        for center in range(n):
            expand(center, center)      # Odd-length palindromes
            expand(center, center + 1)  # Even-length palindromes

        return cuts[n - 1]