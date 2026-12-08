class Solution:
    def isPalindrome(self, s: str) -> bool:
        val = [char.lower() for char in s if char.isalnum()]
        i, j = 0, len(val) -1
        while i < j:
            if val[i] != val[j]:
                return False
            
            i+=1
            j-=1
        else:
            return True