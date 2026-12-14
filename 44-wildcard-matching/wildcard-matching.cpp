class Solution {
public:
    bool isMatch(string s, string p) {
        int sIdx = 0, pIdx = 0;
        int starIdx = -1, matchIdx = 0;

        while (sIdx < s.length()) {
            // 1. Exact character match or '?' wildcard
            if (pIdx < p.length() && (p[pIdx] == '?' || p[pIdx] == s[sIdx])) {
                sIdx++;
                pIdx++;
            }
            // 2. '*' found: record its position and advance pattern pointer
            else if (pIdx < p.length() && p[pIdx] == '*') {
                starIdx = pIdx;
                matchIdx = sIdx;
                pIdx++;
            }
            // 3. Mismatch, but we saw a '*' earlier: backtrack and let '*' absorb one more char
            else if (starIdx != -1) {
                pIdx = starIdx + 1;
                matchIdx++;
                sIdx = matchIdx;
            }
            // 4. Mismatch with no '*' to fall back on
            else {
                return false;
            }
        }

        // Consume any trailing '*' in the pattern
        while (pIdx < p.length() && p[pIdx] == '*') {
            pIdx++;
        }

        return pIdx == p.length();
    }
};