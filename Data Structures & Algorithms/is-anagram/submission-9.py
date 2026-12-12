class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import defaultdict
        s_count = defaultdict(int)
        t_count = defaultdict(int)

        for char in s:
            s_count[char] = s_count.get(char, 0) +1
        
        for char in t:
            t_count[char] = t_count.get(char, 0) + 1
        
        return s_count == t_count
