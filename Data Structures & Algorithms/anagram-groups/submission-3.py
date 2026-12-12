class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        val = defaultdict(list)

        for word in strs:
            val["".join(sorted(word))].append(word)
        
        return list(val.values())