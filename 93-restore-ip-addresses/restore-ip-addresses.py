class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        res = []
        n = len(s)
        if n < 4 or n > 12:
            return res

        def backtrack(start: int, parts: list[str]) -> None:
            if len(parts) == 4:
                if start == n:
                    res.append(".".join(parts))
                return

            # Prune if remaining characters cannot form valid remaining parts
            rem_chars = n - start
            rem_parts = 4 - len(parts)
            if rem_chars < rem_parts or rem_chars > rem_parts * 3:
                return

            for length in range(1, 4):
                if start + length > n:
                    break
                segment = s[start : start + length]
                # Disallow leading zeros and values > 255
                if (length > 1 and segment[0] == "0") or int(segment) > 255:
                    continue
                parts.append(segment)
                backtrack(start + length, parts)
                parts.pop()

        backtrack(0, [])
        return res