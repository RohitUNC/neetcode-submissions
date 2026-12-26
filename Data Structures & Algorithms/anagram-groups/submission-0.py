class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        def getKey(key_val):
            count = [0]*26
            for k,v in key_val.items():
                count[ord(k) - ord('a')] += v
            return tuple(count)
                
        res = defaultdict(list)
        for s in strs:
            hashv = Counter(s)
            res[getKey(hashv)].append(s)
        
        return [v for v in res.values()]
        