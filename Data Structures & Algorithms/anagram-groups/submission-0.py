from collections import defaultdict 
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        counter = defaultdict(list)

        for s in strs:
            t = s
            t = "".join(sorted(t))
            counter[t].append(s)
        
        res = []

        for s, v in counter.items():
            res.append(v)

        return res