class Solution:
    def countValidSubstrings(self, s: str) -> int:
        ans = 0
        last = -1
        for r in range(len(s)):
            if r >= 2 and s[r-2:r+1] == "abc":
                last = r - 2
            ans += r - last
        return ans