class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        ans = defaultdict(list)

        for word in strs:
            k_word = "".join(sorted(word))
            ans[k_word].append(word)
        
        return [v for v in ans.values()]
                
        
