class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        str_1 = {}
        str_2 = {}

        for char in s:
            str_1[char] = str_1.get(char, 0) + 1
        
        for char in t:
            str_2[char] = str_2.get(char, 0) + 1
        
        for char, count in str_1.items():
            if char not in str_2 or str_2[char] != count:
                return False
        for char, count in str_2.items():
            if char not in str_1 or str_1[char] != count:
                return False
                
        return True