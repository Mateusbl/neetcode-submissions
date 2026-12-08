class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen_on_s = {}
        seen_on_t = {}
        if len(s) != len(t):
            return False
        for ch in s:
            seen_on_s[ch] = seen_on_s.get(ch,0) + 1
        for ch in t:
            seen_on_t[ch] = seen_on_t.get(ch,0) + 1
        if seen_on_s == seen_on_t:
            return True
        return False


        