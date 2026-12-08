class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        anagrams = dict()

        for word in strs:
            key = "".join(sorted(word))

            if key not in anagrams:
                anagrams[key] = []
            
            anagrams[key].append(word)
        
        return [word_list for word_list in anagrams.values()]