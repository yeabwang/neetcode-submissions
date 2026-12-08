class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) < len(t):
            s, t = t, s
        
        s_count = {}
        t_count = {}

        for char in s:
            s_count[char] = s_count.get(char, 0) + 1
        for char in t:
            t_count[char] = t_count.get(char, 0) + 1
        
        for k, v in s_count.items():
            if s_count[k] != t_count.get(k, 0):
                return False
        else:
            return True