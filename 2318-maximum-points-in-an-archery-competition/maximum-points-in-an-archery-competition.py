class Solution:
    def maximumBobPoints(self, numArrows: int, aliceArrows: list[int]) -> list[int]:
        best_score = -1
        best_mask = 0

        # Enumerate all subsets of sections 1..11 (section 0 yields 0 points)
        for mask in range(1 << 12):
            arrows_used = 0
            score = 0
            for k in range(1, 12):
                if (mask >> k) & 1:
                    arrows_used += aliceArrows[k] + 1
                    score += k

            if arrows_used <= numArrows and score > best_score:
                best_score = score
                best_mask = mask

        # Reconstruct bobArrows from the optimal bitmask
        bobArrows = [0] * 12
        remaining = numArrows
        for k in range(1, 12):
            if (best_mask >> k) & 1:
                bobArrows[k] = aliceArrows[k] + 1
                remaining -= bobArrows[k]

        # Place any leftover arrows in section 0
        bobArrows[0] = remaining
        return bobArrows