from collections import defaultdict

class Solution:

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)

        for word in strs:
            key = "".join(sorted(word))
            
            if key not in anagrams:
                anagrams[key] = []
            
            anagrams[key].append(word)
        
        answer = [vals for vals in anagrams.values()]

        return answer

