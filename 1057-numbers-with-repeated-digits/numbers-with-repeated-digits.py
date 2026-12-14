import math

class Solution:
    def numDupDigitsAtMostN(self, n: int) -> int:
        digits = [int(d) for d in str(n)]
        length = len(digits)
        unique_count = 0
        
        # 1. Count unique-digit numbers with fewer digits than n
        for i in range(1, length):
            unique_count += 9 * math.perm(9, i - 1)
            
        # 2. Count unique-digit numbers with the same number of digits as n
        seen = set()
        for i, digit in enumerate(digits):
            start = 1 if i == 0 else 0
            for d in range(start, digit):
                if d not in seen:
                    unique_count += math.perm(9 - i, length - 1 - i)
            if digit in seen:
                return n - unique_count
            seen.add(digit)
            
        # 3. Include n itself if all digits are distinct
        return n - (unique_count + 1)