from collections import Counter

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        if len(word) > rows * cols:
            return False

        # Prune if board lacks required character counts
        board_counts = Counter(ch for row in board for ch in row)
        word_counts = Counter(word)
        if any(word_counts[ch] > board_counts[ch] for ch in word_counts):
            return False

        # Start from the rarer end of the word to minimize DFS branches
        if board_counts[word[-1]] < board_counts[word[0]]:
            word = word[::-1]

        def dfs(r: int, c: int, idx: int) -> bool:
            if idx == len(word):
                return True
            if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[idx]:
                return False

            temp, board[r][c] = board[r][c], "#"
            found = (
                dfs(r + 1, c, idx + 1)
                or dfs(r - 1, c, idx + 1)
                or dfs(r, c + 1, idx + 1)
                or dfs(r, c - 1, idx + 1)
            )
            board[r][c] = temp
            return found

        return any(
            dfs(r, c, 0)
            for r in range(rows)
            for c in range(cols)
            if board[r][c] == word[0]
        )