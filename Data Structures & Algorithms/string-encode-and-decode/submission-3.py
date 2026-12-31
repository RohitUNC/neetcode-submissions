class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for s in strs:
            fs = f"{len(s)}#{s}"
            encoded.append(fs)
        #print (encoded)
        return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        
        L = len(s)
        res = []
        n, currn, currs = 0, "", ""
        i = 0
        j = 0
        while i < L:
            j = i
            while s[i] != '#':                
                i += 1
            n = int(s[j:i])
            i += 1
            j = i
            res.append(s[j:j+n])
            i = j+n

        #print(res)
        return res




