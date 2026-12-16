class Solution:
    def countCombinations(self, pieces: list[str], positions: list[list[int]]) -> int:
        ROOK_DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        BISHOP_DIRS = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        DIRS = {
            "rook": ROOK_DIRS,
            "bishop": BISHOP_DIRS,
            "queen": ROOK_DIRS + BISHOP_DIRS,
        }

        n = len(pieces)
        # Precompute all legal (start_r, start_c, dx, dy, steps) moves for each piece
        all_moves = []
        for piece, (r, c) in zip(pieces, positions):
            moves = [(r, c, 0, 0, 0)]  # Option to stay on starting square
            for dx, dy in DIRS[piece]:
                for step in range(1, 8):
                    nr, nc = r + dx * step, c + dy * step
                    if 1 <= nr <= 8 and 1 <= nc <= 8:
                        moves.append((r, c, dx, dy, step))
                    else:
                        break
            all_moves.append(moves)

        def compatible(m1: tuple, m2: tuple) -> bool:
            r1, c1, dx1, dy1, s1 = m1
            r2, c2, dx2, dy2, s2 = m2
            for t in range(1, max(s1, s2) + 1):
                t1, t2 = min(t, s1), min(t, s2)
                if (r1 + dx1 * t1, c1 + dy1 * t1) == (r2 + dx2 * t2, c2 + dy2 * t2):
                    return False
            return True

        chosen = []

        def backtrack(idx: int) -> int:
            if idx == n:
                return 1
            total = 0
            for move in all_moves[idx]:
                if all(compatible(move, prev) for prev in chosen):
                    chosen.append(move)
                    total += backtrack(idx + 1)
                    chosen.pop()
            return total

        return backtrack(0)