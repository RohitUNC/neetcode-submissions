class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter_s = Counter(s)
        counter_t = Counter(t)
        if len(counter_s) != len(counter_t):
            return False
        for x in counter_s:
            if counter_s[x] != counter_t[x]:
                return False
        return True

        