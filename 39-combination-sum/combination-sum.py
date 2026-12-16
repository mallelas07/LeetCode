class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        candidates.sort()  # Sort to enable early pruning
        
        def backtrack(start: int, path: list[int], remaining: int):
            if remaining == 0:
                res.append(path[:])
                return
            
            for i in range(start, len(candidates)):
                # Pruning: since candidates is sorted, no further numbers can fit
                if candidates[i] > remaining:
                    break
                
                path.append(candidates[i])
                # Pass 'i' instead of 'i + 1' because elements can be reused
                backtrack(i, path, remaining - candidates[i])
                path.pop()  # Backtrack
                
        backtrack(0, [], target)
        return res