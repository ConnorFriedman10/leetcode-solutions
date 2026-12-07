class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()                 # chars in window s[l..r]
        l = best = 0
        for r, ch in enumerate(s):   # grow the window on the right
            while ch in seen:        # duplicate: shrink from the left
                seen.remove(s[l])
                l += 1
            seen.add(ch)
            best = max(best, r - l + 1)
        return best