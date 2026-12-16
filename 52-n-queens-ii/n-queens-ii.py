class Solution:
    def totalNQueens(self, n: int) -> int:
        cols = set()
        diag1 = set()  # row - col
        diag2 = set()  # row + col
        
        def backtrack(row: int) -> int:
            # Base case: all n queens placed successfully
            if row == n:
                return 1
            
            count = 0
            for col in range(n):
                if col in cols or (row - col) in diag1 or (row + col) in diag2:
                    continue
                
                # Place queen
                cols.add(col)
                diag1.add(row - col)
                diag2.add(row + col)
                
                count += backtrack(row + 1)
                
                # Backtrack
                cols.remove(col)
                diag1.remove(row - col)
                diag2.remove(row + col)
                
            return count
            
        return backtrack(0)