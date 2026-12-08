class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        str_1 = {}
        str_2 = {}

        for char in s:
            str_1[char] = str_1.get(char, 0) +1
        
        for char in t:
            str_2[char] = str_2.get(char, 0) + 1
        

        if len(str_1) != len(str_2):
            return False
        
        for char, count in str_1.items():
            if str_2.get(char) != count:
                return False
        else:
            return True